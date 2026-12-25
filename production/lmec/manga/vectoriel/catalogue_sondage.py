"""Contrôle des animations de sondage.py (plans de sondage : tirer, stratifier, grapper, pondérer), sans Manim.
Même contrat que catalogue.py : PageInvalide si les données sont incohérentes, sinon le nombre d'étapes."""
from __future__ import annotations

from ..pages import PageInvalide
from .catalogue import _exiger


def plans_tirage(d: dict) -> int:
    """Une population en blocs de `par_bloc` individus, rangés par zone ; un même nombre n d'individus est tiré de trois
    façons : au hasard dans toute la population, dans chaque zone (strates, allocation proportionnelle), par blocs entiers.
    Étapes : population ; tirage aléatoire simple ; tirage stratifié ; tirage par grappes."""
    _exiger(d, "zones", "par_bloc", "n")
    if not 2 <= len(d["zones"]) <= 3:
        raise PageInvalide("vecto plans_tirage : 2 ou 3 zones")
    for z in d["zones"]:
        _exiger(z, "nom", "blocs")
    blocs, b, n = sum(z["blocs"] for z in d["zones"]), d["par_bloc"], d["n"]
    if blocs != 10 or b not in (8, 10, 12):
        raise PageInvalide("vecto plans_tirage : 10 blocs en tout, de 8, 10 ou 12 individus")
    if n % b or not 1 <= n // b <= 4:
        raise PageInvalide("vecto plans_tirage : n doit remplir 1 à 4 blocs entiers")
    if any((n * z["blocs"]) % blocs for z in d["zones"]):
        raise PageInvalide("vecto plans_tirage : l'allocation proportionnelle doit tomber sur des entiers")
    return 4


def variance_strates(d: dict) -> int:
    """La variance de la population coupée en deux (dans les strates, entre les strates) : le tirage stratifié
    proportionnel enlève la seconde part, l'allocation de Neyman réduit encore la première.
    Étapes : variance totale ; les deux parts ; plan proportionnel ; plan de Neyman."""
    _exiger(d, "strates", "n")
    if not 2 <= len(d["strates"]) <= 4 or d["n"] < 2:
        raise PageInvalide("vecto variance_strates : 2 à 4 strates et n au moins 2")
    for s in d["strates"]:
        _exiger(s, "poids", "moyenne", "ecart")
        if not 0 < s["poids"] < 1 or s["ecart"] <= 0:
            raise PageInvalide("vecto variance_strates : 0 < poids < 1 et écart-type positif")
    if abs(sum(s["poids"] for s in d["strates"]) - 1) > 1e-9:
        raise PageInvalide("vecto variance_strates : la somme des poids des strates vaut 1")
    return 4


def effet_grappe(d: dict) -> int:
    """m grappes de b individus, colorés selon leur réponse : quand la corrélation intra-grappe rho change, les couleurs
    se mélangent ou se regroupent, et la taille efficace n / (1 + (b − 1) rho) est recalculée.
    Étapes : les grappes tirées ; puis une par valeur de rho."""
    _exiger(d, "m", "b", "rhos")
    if d["m"] not in (6, 8, 10) or not 4 <= d["b"] <= 25:
        raise PageInvalide("vecto effet_grappe : m vaut 6, 8 ou 10, et b va de 4 à 25")
    if not 1 <= len(d["rhos"]) <= 4 or any(not 0 <= r <= 1 for r in d["rhos"]):
        raise PageInvalide("vecto effet_grappe : 1 à 4 valeurs de rho entre 0 et 1")
    return 1 + len(d["rhos"])


def poids_echantillon(d: dict) -> int:
    """Un échantillon dont les strates n'ont pas les proportions de la population : chaque réponse reçoit son poids
    N_h / n_h, la barre de l'échantillon reprend la forme de la population et la moyenne glisse vers sa vraie place.
    Étapes : échantillon et moyenne brute ; poids ; barre repondérée et moyenne qui glisse ; calcul final."""
    _exiger(d, "strates", "axe")
    if not 2 <= len(d["strates"]) <= 3:
        raise PageInvalide("vecto poids_echantillon : 2 ou 3 strates")
    for s in d["strates"]:
        _exiger(s, "nom", "N", "n", "moyenne")
        if not 0 < s["n"] <= s["N"] or s["N"] % s["n"]:
            raise PageInvalide("vecto poids_echantillon : le poids N / n doit être un entier")
        if not d["axe"]["min"] <= s["moyenne"] <= d["axe"]["max"]:
            raise PageInvalide("vecto poids_echantillon : moyenne hors de l'axe")
    return 4


SONDAGE = {f.__name__: f for f in (plans_tirage, variance_strates, effet_grappe, poids_echantillon)}
