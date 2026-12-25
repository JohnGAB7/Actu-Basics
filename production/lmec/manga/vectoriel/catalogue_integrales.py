"""Contrôle des données des animations d'integrales.py (Parcours mathématiques, vidéo 7), sans Manim."""
from __future__ import annotations

from ..pages import PageInvalide


def _val(coefs, x) -> float:
    return sum(c * x ** i for i, c in enumerate(coefs))


def _cadre(d: dict, nom: str, *cles) -> None:
    from .catalogue import _axe, _exiger
    _exiger(d, "coefs", "x", "y", "tex", *cles)
    _axe(d["x"], "x")
    _axe(d["y"], "y")
    if not d["coefs"] or not all(isinstance(c, (int, float)) for c in d["coefs"]):
        raise PageInvalide(f"vecto {nom} : coefs = nombres [c0, c1, c2…]")


def _dans(d: dict, nom: str, u, v, axe: str = "y", f=None) -> None:
    """La courbe tient dans le repère entre u et v."""
    if not d["x"]["min"] <= u < v <= d["x"]["max"]:
        raise PageInvalide(f"vecto {nom} : intervalle [{u}, {v}] hors du repère")
    f = f or (lambda x: _val(d["coefs"], x))
    ys = [f(u + (v - u) * k / 200) for k in range(201)]
    if min(ys) < d[axe]["min"] - 1e-9 or max(ys) > d[axe]["max"] + 1e-9:
        raise PageInvalide(f"vecto {nom} : la courbe sort du repère ({min(ys):.3g} à {max(ys):.3g})")


def _racine(d: dict, nom: str) -> None:
    c = d["zero"]
    if not d["a"] < c < d["b"] or abs(_val(d["coefs"], c)) > 1e-9:
        raise PageInvalide(f"vecto {nom} : « zero » doit être une racine de f entre a et b")
    pas = (d["b"] - d["a"]) / 200
    signes = [{_val(d["coefs"], u + (v - u) * k / 50) > 0 for k in range(1, 50)} for u, v in ((d["a"], c), (c, d["b"]))]
    if any(len(s) != 1 for s in signes) or signes[0] == signes[1] or pas <= 0:
        raise PageInvalide(f"vecto {nom} : f doit changer de signe une seule fois, en « zero »")


def rectangles_integrale(d: dict) -> int:
    """Rectangles par-dessous et par-dessus une fonction monotone positive, de plus en plus fins, avec le tableau des
    deux sommes. Étapes : courbe et aire cherchée ; une par nombre de tranches (`n`) ; valeur exacte."""
    n = "rectangles_integrale"
    _cadre(d, n, "a", "b", "n", "nom")
    _dans(d, n, d["a"], d["b"])
    ys = [_val(d["coefs"], d["a"] + (d["b"] - d["a"]) * k / 200) for k in range(201)]
    dif = [q - p for p, q in zip(ys, ys[1:])]
    if min(ys) < 0 or not (all(x >= 0 for x in dif) or all(x <= 0 for x in dif)):
        raise PageInvalide(f"vecto {n} : f positive et monotone sur [a, b]")
    if not 1 <= len(d["n"]) <= 4 or list(d["n"]) != sorted(set(d["n"])) or not all(isinstance(k, int) and 2 <= k <= 100 for k in d["n"]):
        raise PageInvalide(f"vecto {n} : 1 à 4 nombres de tranches croissants, entre 2 et 100")
    return len(d["n"]) + 2


def aire_signee(d: dict) -> int:
    """Aire au-dessus de l'axe comptée en plus, au-dessous en moins. Étapes : courbe ; première partie ; seconde
    partie ; somme."""
    _cadre(d, "aire_signee", "a", "b", "zero")
    _dans(d, "aire_signee", d["a"], d["b"])
    _racine(d, "aire_signee")
    return 4


def famille_primitives(d: dict) -> int:
    """Les primitives F + C, décalées verticalement : même pente en chaque abscisse ; une condition F(0) = k en choisit
    une. Étapes : courbe C = première constante ; autres courbes ; tangentes parallèles ; condition."""
    n = "famille_primitives"
    _cadre(d, n, "constantes", "condition", "x_tangente", "tex_primitives")
    if not 2 <= len(d["constantes"]) <= 4 or d["condition"] not in d["constantes"]:
        raise PageInvalide(f"vecto {n} : 2 à 4 constantes, dont la condition")
    if not d["x"]["min"] < d["x_tangente"] < d["x"]["max"]:
        raise PageInvalide(f"vecto {n} : x_tangente hors du repère")
    for c in d["constantes"]:
        y = sum(k * d["x_tangente"] ** (i + 1) / (i + 1) for i, k in enumerate(d["coefs"])) + c
        if not d["y"]["min"] <= y <= d["y"]["max"] or not d["y"]["min"] <= c <= d["y"]["max"]:
            raise PageInvalide(f"vecto {n} : le point de tangence de C = {c} sort du repère")
    return 4


def aire_accumulee(d: dict) -> int:
    """En haut f, en bas l'aire accumulée A(x) tracée pendant que la surface se remplit : la pente de A est la hauteur
    de f. Étapes : repères ; de a à x_tangente ; tangente ; passage par le zéro jusqu'à b ; A' = f."""
    from .catalogue import _axe, _exiger
    n = "aire_accumulee"
    _cadre(d, n, "a", "b", "zero", "x_tangente")
    _exiger(d, "y_aire")
    _axe(d["y_aire"], "y_aire")
    _dans(d, n, d["a"], d["b"])
    prim = lambda x: sum(k * x ** (i + 1) / (i + 1) for i, k in enumerate(d["coefs"]))    # noqa: E731
    _dans(d, n, d["a"], d["b"], "y_aire", lambda x: prim(x) - prim(d["a"]))
    _racine(d, n)
    if not d["a"] < d["x_tangente"] < d["zero"]:
        raise PageInvalide(f"vecto {n} : x_tangente entre a et le zéro")
    return 5


def valeur_moyenne(d: dict) -> int:
    """La surface sous la courbe se nivelle en un rectangle de même aire : sa hauteur est la valeur moyenne.
    Étapes : courbe ; aire ; rectangle ; valeur."""
    _cadre(d, "valeur_moyenne", "a", "b")
    _dans(d, "valeur_moyenne", d["a"], d["b"])
    if min(_val(d["coefs"], d["a"] + (d["b"] - d["a"]) * k / 200) for k in range(201)) < -1e-9:
        raise PageInvalide("vecto valeur_moyenne : f positive sur [a, b]")
    return 4


INTEGRALES = {f.__name__: f for f in (rectangles_integrale, aire_signee, famille_primitives, aire_accumulee, valeur_moyenne)}
