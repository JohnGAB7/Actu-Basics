"""Contrôle des animations de exploration.py (nettoyer un tableau, comparer deux groupes à x égal), sans Manim.
Même contrat que catalogue.py : PageInvalide si les données sont incohérentes, sinon le nombre d'étapes."""
from __future__ import annotations

from ..pages import PageInvalide
from .catalogue import _exiger
from .catalogue_liaisons import _nuage


def nettoyer_table(d: dict) -> int:
    """Un tableau brut sur deux colonnes de lignes : une ligne copiée est barrée, une valeur impossible est corrigée,
    une ligne incomplète est mise de côté ; le compte des lignes suit à droite.
    Étapes : tableau brut ; copie ; correction ; valeur manquante ; bilan."""
    _exiger(d, "colonnes", "lignes", "doublon", "corriger", "manquante")
    n, k = len(d["lignes"]), len(d["colonnes"])
    if not 6 <= n <= 16 or not 2 <= k <= 5 or any(len(l) != k for l in d["lignes"]):
        raise PageInvalide("vecto nettoyer_table : 6 à 16 lignes, 2 à 5 colonnes, autant de cellules que de colonnes")
    i, j = d["doublon"]
    if not 0 <= i < j < n or d["lignes"][i] != d["lignes"][j]:
        raise PageInvalide("vecto nettoyer_table : `doublon` attend deux lignes identiques, la première d'abord")
    c = d["corriger"]
    _exiger(c, "ligne", "colonne", "valeur")
    if not 0 <= c["ligne"] < n or not 0 <= c["colonne"] < k:
        raise PageInvalide("vecto nettoyer_table : cellule à corriger hors du tableau")
    m = d["manquante"]
    if not 0 <= m < n or not any(str(v) in ("", "?", "—") for v in d["lignes"][m]):
        raise PageInvalide("vecto nettoyer_table : `manquante` attend une ligne qui contient « ? »")
    if len({i, j, c["ligne"], m}) != 4:
        raise PageInvalide("vecto nettoyer_table : les trois problèmes sont sur des lignes différentes")
    return 5


def groupes_sur_droite(d: dict) -> int:
    """Deux groupes dans un nuage : l'écart brut entre leurs moyennes, la droite commune, puis la part de l'écart due à
    la différence de x (pente × écart des x moyens).
    Étapes : axes et points ; points moyens et écart brut ; droite ; escalier et part expliquée."""
    _exiger(d, "groupes")
    if len(d["groupes"]) != 2:
        raise PageInvalide("vecto groupes_sur_droite : deux groupes")
    for g in d["groupes"]:
        _exiger(g, "nom", "x", "y")
        if len(g["x"]) != len(g["y"]) or len(g["x"]) < 2:
            raise PageInvalide("vecto groupes_sur_droite : autant de x que de y, au moins 2 points par groupe")
    a, b = d["groupes"]
    _nuage(d, a["x"] + b["x"], a["y"] + b["y"], "groupes_sur_droite")
    if not sum(a["x"]) / len(a["x"]) < sum(b["x"]) / len(b["x"]):
        raise PageInvalide("vecto groupes_sur_droite : le premier groupe a le plus petit x moyen")
    return 4


EXPLORATION = {f.__name__: f for f in (nettoyer_table, groupes_sur_droite)}
