"""Contrôle des animations de echantillonnage.py (paramètre et statistique, distribution d'échantillonnage), sans
Manim. Même contrat que catalogue.py : PageInvalide si les données sont incohérentes, sinon le nombre d'étapes."""
from __future__ import annotations

from itertools import combinations, product

from ..pages import PageInvalide
from .catalogue import _exiger

STATISTIQUES = {"moyenne": lambda e: sum(e) / len(e), "maximum": max}


def echantillons(valeurs, taille: int, remise: bool) -> list[tuple]:
    """Tous les échantillons possibles : couples ordonnés avec remise, parties sans remise (équiprobables)."""
    return list(product(valeurs, repeat=taille)) if remise else list(combinations(valeurs, taille))


def loi_moyenne(probas, n: int) -> list[float]:
    """Loi exacte de la somme de n tirages indépendants dans {0, 1, 2…} de probabilités `probas` (la moyenne vaut
    somme / n)."""
    loi = [1.0]
    for _ in range(n):
        suite = [0.0] * (len(loi) + len(probas) - 1)
        for i, a in enumerate(loi):
            for j, b in enumerate(probas):
                suite[i + j] += a * b
        loi = suite
    return loi


def parametre_statistique(d: dict) -> int:
    """Une population de points dont certains ont le caractère étudié (paramètre p fixe), puis trois échantillons
    entourés tour à tour : la proportion observée change, p ne bouge pas. Étapes : population et p ; une par
    échantillon (rangs à partir de 0)."""
    _exiger(d, "caractere", "echantillons", "nom")
    c, e = d["caractere"], d["echantillons"]
    if not 10 <= len(c) <= 40 or set(c) != {0, 1}:
        raise PageInvalide("vecto parametre_statistique : caractere = 10 à 40 valeurs 0 ou 1")
    if not 2 <= len(e) <= 3 or len({len(x) for x in e}) != 1:
        raise PageInvalide("vecto parametre_statistique : 2 ou 3 échantillons de même taille")
    for x in e:
        if len(set(x)) != len(x) or not all(isinstance(i, int) and 0 <= i < len(c) for i in x):
            raise PageInvalide("vecto parametre_statistique : rangs distincts, dans la population")
    return 1 + len(e)


def tous_les_echantillons(d: dict) -> int:
    """Tous les échantillons de taille 2 d'une petite population, leur statistique (moyenne ou maximum), puis les
    résultats empilés sur un axe : c'est la distribution d'échantillonnage. Étapes : population et paramètre ;
    échantillons ; empilement ; probabilités et espérance."""
    _exiger(d, "valeurs")
    v = d["valeurs"]
    if not 3 <= len(v) <= 5 or len(set(v)) != len(v) or not all(isinstance(x, int) for x in v):
        raise PageInvalide("vecto tous_les_echantillons : 3 à 5 entiers distincts")
    if d.get("statistique", "moyenne") not in STATISTIQUES:
        raise PageInvalide("vecto tous_les_echantillons : statistique = moyenne ou maximum")
    if len(echantillons(v, 2, bool(d.get("remise")))) > 16:
        raise PageInvalide("vecto tous_les_echantillons : 16 échantillons au plus")
    return 4


def _loi(d: dict, nom: str):
    _exiger(d, "probas")
    p = d["probas"]
    if not 3 <= len(p) <= 9 or min(p) < 0 or abs(sum(p) - 1) > 1e-9:
        raise PageInvalide(f"vecto {nom} : 3 à 9 probabilités de somme 1")


def trois_distributions(d: dict) -> int:
    """Trois distributions à ne pas confondre, sur le même axe : la population, un échantillon de taille n (effectifs
    observés), la loi exacte de la moyenne pour cette taille. Étapes : une par distribution, puis comparaison."""
    _loi(d, "trois_distributions")
    _exiger(d, "effectifs", "nom")
    if len(d["effectifs"]) != len(d["probas"]) or not 5 <= sum(d["effectifs"]) <= 100:
        raise PageInvalide("vecto trois_distributions : autant d'effectifs que de valeurs, taille 5 à 100")
    return 4


def taille_echantillon(d: dict) -> int:
    """La loi exacte de la moyenne pour des tailles croissantes, sur le même axe, avec la probabilité de tomber à
    `tolerance` près de la moyenne de la population. Étapes : une par taille."""
    _loi(d, "taille_echantillon")
    _exiger(d, "tailles", "tolerance", "nom")
    t = d["tailles"]
    if not 2 <= len(t) <= 4 or t != sorted(set(t)) or t[0] < 1 or t[-1] > 200:
        raise PageInvalide("vecto taille_echantillon : 2 à 4 tailles croissantes, de 1 à 200")
    if d["tolerance"] <= 0:
        raise PageInvalide("vecto taille_echantillon : tolérance positive")
    return len(t)


ECHANTILLONNAGE = {f.__name__: f for f in (parametre_statistique, tous_les_echantillons, trois_distributions,
                                           taille_echantillon)}
