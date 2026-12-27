"""Contrôle des animations de liaisons.py (corrélation ou causalité, droite des moindres carrés), sans Manim.
Même contrat que catalogue.py : PageInvalide si les données sont incohérentes, sinon le nombre d'étapes."""
from __future__ import annotations

from ..pages import PageInvalide
from .catalogue import _axe, _exiger


def _nuage(d: dict, x, y, nom: str):
    _exiger(d, "axe_x", "axe_y")
    _axe(d["axe_x"], "des x")
    _axe(d["axe_y"], "des y")
    if len(x) != len(y) or not 3 <= len(x) <= 24:
        raise PageInvalide(f"vecto {nom} : 3 à 24 points, autant de x que de y")
    if len(set(x)) < 2 or len(set(y)) < 2:
        raise PageInvalide(f"vecto {nom} : x et y doivent varier")
    if not all(d["axe_x"]["min"] <= v <= d["axe_x"]["max"] for v in x) or \
            not all(d["axe_y"]["min"] <= v <= d["axe_y"]["max"] for v in y):
        raise PageInvalide(f"vecto {nom} : point hors des axes")


def droite(x, y) -> tuple[float, float]:
    """Pente a = cov(x, y) / var(x) et ordonnée à l'origine b = ȳ − a x̄ de la droite des moindres carrés."""
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    a = sum((u - mx) * (v - my) for u, v in zip(x, y)) / sum((u - mx) ** 2 for u in x)
    return a, my - a * mx


def schema_causal(d: dict) -> int:
    """X et Y corrélés, la flèche directe barrée, puis la cause commune Z qui agit sur les deux.
    Étapes : association ; flèche directe mise en doute ; cause commune et ses deux flèches ; conclusion."""
    _exiger(d, "x", "y", "z")
    return 4


def facteur_confusion(d: dict) -> int:
    """Nuage corrélé, puis coloré selon un troisième facteur : la corrélation disparaît dans chaque groupe.
    Étapes : axes et points ; corrélation globale ; couleurs des groupes ; corrélation dans chaque groupe."""
    _exiger(d, "groupes")
    if len(d["groupes"]) != 2:
        raise PageInvalide("vecto facteur_confusion : deux groupes")
    for g in d["groupes"]:
        _exiger(g, "nom", "x", "y")
        _nuage(d, g["x"], g["y"], "facteur_confusion")
    return 4


def moindres_carres(d: dict) -> int:
    """La droite pivote autour du point moyen ; les carrés des résidus et leur somme S(a) suivent, S(a) dessine une
    parabole dont le bas donne la meilleure pente. Étapes : points et point moyen ; droite d'essai et résidus ;
    carrés et somme ; droite qui pivote ; meilleure droite."""
    _exiger(d, "x", "y", "essai", "axe_pente")
    _nuage(d, d["x"], d["y"], "moindres_carres")
    _axe(d["axe_pente"], "des pentes")
    a, _ = droite(d["x"], d["y"])
    if not all(d["axe_pente"]["min"] <= p <= d["axe_pente"]["max"] for p in (d["essai"], a, 2 * a - d["essai"])):
        raise PageInvalide("vecto moindres_carres : la pente d'essai et son symétrique doivent tenir sur axe_pente")
    if abs(d["essai"] - a) < 1e-9:
        raise PageInvalide("vecto moindres_carres : la droite d'essai est déjà la meilleure")
    return 5


def droite_prediction(d: dict) -> int:
    """La droite des moindres carrés, une prédiction lue sur la droite, puis (avec `extrapoler`) une prédiction hors
    des données. Étapes : points et droite ; prédiction ; [extrapolation]."""
    _exiger(d, "x", "y", "predire")
    _nuage(d, d["x"], d["y"], "droite_prediction")
    a, b = droite(d["x"], d["y"])
    if not min(d["x"]) <= d["predire"] <= max(d["x"]):
        raise PageInvalide("vecto droite_prediction : `predire` reste dans l'intervalle des données")
    vus = [d["predire"]]
    if "extrapoler" in d:
        if min(d["x"]) <= d["extrapoler"] <= max(d["x"]):
            raise PageInvalide("vecto droite_prediction : `extrapoler` sort de l'intervalle des données")
        vus.append(d["extrapoler"])
    for v in vus:
        if not d["axe_x"]["min"] <= v <= d["axe_x"]["max"] or not d["axe_y"]["min"] <= a * v + b <= d["axe_y"]["max"]:
            raise PageInvalide("vecto droite_prediction : prédiction hors des axes")
    return 3 if "extrapoler" in d else 2


LIAISONS = {f.__name__: f for f in (schema_causal, facteur_confusion, moindres_carres, droite_prediction)}
