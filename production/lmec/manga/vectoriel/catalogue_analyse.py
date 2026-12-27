"""Contrôle des animations d'analyse de analyse.py (Taylor, intégrales, changements de variables), sans Manim.
Même contrat que catalogue.py : PageInvalide si les données sont incohérentes, sinon le nombre d'étapes."""
from __future__ import annotations

from ..pages import PageInvalide
from .catalogue import _axe, _exiger


def _entre(v, lo, hi) -> bool:
    return lo <= v <= hi


def taylor_approche(d: dict) -> int:
    """Une fonction (`fonction` : exp ou ln1p) et ses polynômes de Taylor en 0, aux ordres croissants `ordres`
    (1 à 3 ordres entre 1 et 9) ; l'écart est mesuré en `x`.
    Étapes : axes et courbe ; une par ordre ; valeurs comparées en x."""
    _exiger(d, "fonction", "ordres", "x", "axe_x", "axe_y")
    _axe(d["axe_x"], "des x")
    _axe(d["axe_y"], "des y")
    if d["fonction"] not in ("exp", "ln1p"):
        raise PageInvalide("vecto taylor_approche : `fonction` vaut exp ou ln1p")
    o = list(d["ordres"])
    if not 1 <= len(o) <= 3 or o != sorted(set(o)) or not all(isinstance(k, int) and 1 <= k <= 9 for k in o):
        raise PageInvalide("vecto taylor_approche : 1 à 3 ordres entiers croissants, de 1 à 9")
    ax, ay = d["axe_x"], d["axe_y"]
    if not ax["min"] <= 0 <= ax["max"] or not ay["min"] <= 0 <= ay["max"]:
        raise PageInvalide("vecto taylor_approche : les deux axes contiennent 0 (développement en 0)")
    if not ax["min"] < d["x"] < ax["max"] or d["x"] == 0:
        raise PageInvalide("vecto taylor_approche : `x` est sur l'axe, différent de 0")
    if d["fonction"] == "ln1p" and d["x"] <= -1:
        raise PageInvalide("vecto taylor_approche : ln(1 + x) demande x > -1")
    return len(o) + 2


def aire_rectangles(d: dict) -> int:
    """Aire sous f(x) = x², de 0 à `b`, approchée par des rectangles (bord droit) de plus en plus fins.
    Étapes : axes et courbe ; une par nombre de rectangles de `n` (2 à 4, croissants, 2 à 60) ; aire exacte b³/3."""
    _exiger(d, "b", "n")
    n = list(d["n"])
    if not 2 <= len(n) <= 4 or n != sorted(set(n)) or not all(isinstance(k, int) and 2 <= k <= 60 for k in n):
        raise PageInvalide("vecto aire_rectangles : 2 à 4 nombres de rectangles croissants, de 2 à 60")
    if not 1 <= d["b"] <= 6:
        raise PageInvalide("vecto aire_rectangles : `b` de 1 à 6")
    return len(n) + 2


def aire_substitution(d: dict) -> int:
    """Changement de variable u = x² dans l'intégrale de x exp(-x²), de 0 à `b` : chaque bande de l'aire en x devient
    une bande de même aire en u. Étapes : aire en x découpée ; bande suivie ; aire en u ; égalité des deux aires."""
    _exiger(d, "b", "bandes")
    if not 1 <= d["b"] <= 2.5 or not isinstance(d["bandes"], int) or not 4 <= d["bandes"] <= 12:
        raise PageInvalide("vecto aire_substitution : `b` de 1 à 2,5 et 4 à 12 `bandes`")
    return 4


def domaine_tranches(d: dict) -> int:
    """Triangle 0 ≤ y ≤ x ≤ `c` balayé par des tranches verticales, puis horizontales (deux ordres d'intégration).
    Étapes : domaine ; tranche verticale et ses bornes ; balayage ; tranche horizontale et balayage."""
    _exiger(d, "c")
    if not isinstance(d["c"], int) or not 1 <= d["c"] <= 5:
        raise PageInvalide("vecto domaine_tranches : `c` entier de 1 à 5")
    return 4


def jacobien_grille(d: dict) -> int:
    """La grille du plan (u, v) déformée par x = a u + b v, y = c u + d v (`matrice` [[a, b], [c, d]]) : le carré unité
    devient un parallélogramme d'aire |ad − bc|. Étapes : grille et carré ; transformation ; aire ; jacobien."""
    _exiger(d, "matrice", "axe_x", "axe_y")
    _axe(d["axe_x"], "des x")
    _axe(d["axe_y"], "des y")
    m = d["matrice"]
    if len(m) != 2 or any(len(l) != 2 for l in m) or abs(m[0][0] * m[1][1] - m[0][1] * m[1][0]) < 1e-9:
        raise PageInvalide("vecto jacobien_grille : `matrice` 2 × 2 de déterminant non nul")
    for i, axe in ((0, d["axe_x"]), (1, d["axe_y"])):
        if not all(_entre(m[i][0] * u + m[i][1] * v, axe["min"], axe["max"]) for u in (0, 1) for v in (0, 1)):
            raise PageInvalide("vecto jacobien_grille : l'image du carré unité sort des axes")
    return 4


def cases_polaires(d: dict) -> int:
    """Les cases égales du plan (r, θ) deviennent des cases d'arc dans le plan (x, y), d'aire r dr dθ : plus r est grand,
    plus la case est grande. `rayon` : nombre d'anneaux (3 à 5). Étapes : grille (r, θ) ; grille polaire ; deux cases ;
    côtés dr et r dθ."""
    _exiger(d, "rayon")
    if not isinstance(d["rayon"], int) or not 3 <= d["rayon"] <= 5:
        raise PageInvalide("vecto cases_polaires : `rayon` entier de 3 à 5")
    return 4


def cloche_aire(d: dict) -> int:
    """La cloche exp(-x²/2) : l'aire se remplit depuis le centre, un compteur la mesure et s'arrête près de racine de 2π.
    Étapes : courbe ; aire et compteur ; valeur exacte ; courbe divisée par racine de 2π, d'aire 1."""
    return 4


ANALYSE = {f.__name__: f for f in (taylor_approche, aire_rectangles, aire_substitution, domaine_tranches, jacobien_grille,
                                   cases_polaires, cloche_aire)}
