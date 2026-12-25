"""Contrôle des données des animations sur la dérivée (Parcours mathématiques 5), sans Manim : voir derivees.py."""
from __future__ import annotations

from ..pages import PageInvalide
from .catalogue import _axe, _exiger


def valeur(coefs, x):
    """Polynôme donné par ses coefficients, du terme constant au plus haut degré."""
    return sum(c * x ** k for k, c in enumerate(coefs))


def pente(coefs, x):
    return sum(k * c * x ** (k - 1) for k, c in enumerate(coefs) if k)


def _dans(v, axe, quoi):
    if not axe["min"] - 1e-9 <= v <= axe["max"] + 1e-9:
        raise PageInvalide(f"vecto : {quoi} = {v} hors de l'axe [{axe['min']} ; {axe['max']}]")


def secante_tangente(d: dict) -> int:
    """La corde qui devient tangente, sur un polynôme (`coefs`, terme constant d'abord), au point `a`. `pas` : 2 à 5
    valeurs de h strictement décroissantes vers 0. Étapes : courbe et point ; première corde et sa pente ; h diminue,
    une ligne de tableau par valeur ; tangente et nombre dérivé."""
    _exiger(d, "coefs", "a", "pas", "x", "y")
    _axe(d["x"], "x")
    _axe(d["y"], "y")
    hs = d["pas"]
    if not 2 <= len(hs) <= 5 or any(h <= 0 for h in hs) or any(u <= v for u, v in zip(hs, hs[1:])):
        raise PageInvalide("vecto secante_tangente : 2 à 5 valeurs de h positives, strictement décroissantes")
    for x in (d["a"], d["a"] + hs[0]):
        _dans(x, d["x"], "x")
        _dans(valeur(d["coefs"], x), d["y"], "f(x)")
    return 4


def pente_courbe(d: dict) -> int:
    """La dérivée tracée point par point : la tangente glisse sur la courbe (à gauche), sa pente se trace (à droite).
    `arrets` : trois abscisses croissantes ; `derivee` : formule de la dérivée. Étapes : premier arrêt ; glissement
    vers le deuxième ; vers le troisième ; formule."""
    _exiger(d, "coefs", "arrets", "derivee", "x", "y", "y_pente")
    for k in ("x", "y", "y_pente"):
        _axe(d[k], k)
    r = d["arrets"]
    if len(r) != 3 or not r[0] < r[1] < r[2]:
        raise PageInvalide("vecto pente_courbe : trois arrêts croissants")
    for x in r:
        _dans(x, d["x"], "arrêt")
        _dans(valeur(d["coefs"], x), d["y"], "f(x)")
        _dans(pente(d["coefs"], x), d["y_pente"], "pente")
    return 4


def aire_produit(d: dict) -> int:
    """La règle du produit vue comme une aire : rectangle u × v dont les deux côtés grandissent. Aucune donnée.
    Étapes : rectangle ; les côtés grandissent ; les trois morceaux ajoutés ; h diminue, le coin disparaît."""
    return 4


def chaine_facteurs(d: dict) -> int:
    """La composée comme deux agrandissements successifs. `etiquettes` : trois formules (x, u, y) ; `pas` : petit
    écart sur x ; `facteurs` : les deux dérivées, produit au plus 12 ; `noms` : leurs deux formules.
    Étapes : écart sur x ; sur u ; sur y ; produit des facteurs."""
    _exiger(d, "etiquettes", "pas", "facteurs", "noms")
    f = d["facteurs"]
    if len(d["etiquettes"]) != 3 or len(f) != 2 or len(d["noms"]) != 2:
        raise PageInvalide("vecto chaine_facteurs : trois étiquettes, deux facteurs et leurs deux noms")
    if min(f) <= 1 or f[0] * f[1] > 12:
        raise PageInvalide("vecto chaine_facteurs : facteurs supérieurs à 1, produit au plus 12 (lisibilité)")
    return 4


def approximation_tangente(d: dict) -> int:
    """Prix C(1 + i)^(-n) d'un capital C dû dans n ans, et sa tangente au taux `taux` (pour cent). Étapes : courbe et
    point ; tangente et pente ; `petit` écart de taux : tangente et valeur exacte ; `grand` écart : l'erreur se voit."""
    _exiger(d, "capital", "annees", "taux", "petit", "grand", "x", "y")
    _axe(d["x"], "x")
    _axe(d["y"], "y")
    if not 0 < d["petit"] < d["grand"]:
        raise PageInvalide("vecto approximation_tangente : 0 < petit < grand (en points de pourcentage)")
    _dans(d["taux"] + d["grand"], d["x"], "taux")
    c, n, i = d["capital"], d["annees"], d["taux"] / 100
    _dans(c * (1 + i) ** -n - n * c * (1 + i) ** (-n - 1) * d["grand"] / 100, d["y"], "tangente")
    return 4


DERIVEES = {f.__name__: f for f in (secante_tangente, pente_courbe, aire_produit, chaine_facteurs, approximation_tangente)}
