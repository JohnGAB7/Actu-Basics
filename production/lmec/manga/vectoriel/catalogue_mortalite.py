"""Contrôle des animations de mortalite.py (table de survie, force de mortalité, espérance de vie), sans Manim.
Même contrat que catalogue.py : PageInvalide si les données sont incohérentes, sinon le nombre d'étapes."""
from __future__ import annotations

from ..pages import PageInvalide
from .catalogue import _exiger


def _nombre(d: dict, cle: str, quoi: str, mini: float | None = None, maxi: float | None = None) -> float:
    v = d[cle]
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise PageInvalide(f"vecto {quoi} : {cle} doit être un nombre")
    if (mini is not None and v <= mini) or (maxi is not None and v >= maxi):
        raise PageInvalide(f"vecto {quoi} : {cle} hors de ]{mini} ; {maxi}[")
    return float(v)


def table_survie(d: dict) -> int:
    """Table de Makeham l(x) = k × s^x × g^(c^x) : `k` > 0, `s` et `g` entre 0 et 1, `c` > 1, `omega` (âge limite,
    50 à 130), `age` et `duree` entiers avec age + duree < omega. Étapes : courbe ; deux âges ; survie ; décès."""
    _exiger(d, "k", "s", "g", "c", "omega", "age", "duree")
    _nombre(d, "k", "table_survie", 0)
    _nombre(d, "s", "table_survie", 0, 1)
    _nombre(d, "g", "table_survie", 0, 1)
    _nombre(d, "c", "table_survie", 1)
    om, a, t = d["omega"], d["age"], d["duree"]
    if not all(isinstance(v, int) and not isinstance(v, bool) for v in (om, a, t)):
        raise PageInvalide("vecto table_survie : omega, age et duree entiers")
    if not 50 <= om <= 130 or a < 0 or t < 1 or a + t >= om:
        raise PageInvalide("vecto table_survie : 50 ≤ omega ≤ 130, age ≥ 0, duree ≥ 1, age + duree < omega")
    return 4


def force_mortalite(d: dict) -> int:
    """Force de Makeham μ(x) = A + B × c^x : `A` ≥ 0 (petit), `B` > 0, `c` > 1, `xmax` (entier), `xmin` facultatif
    (20 par défaut, multiple de 10), `ages` (1 à 3 âges entre xmin et xmax). Étapes : courbe ; constante ; doublement ;
    lectures."""
    _exiger(d, "A", "B", "c", "xmax", "ages")
    if not isinstance(d["A"], (int, float)) or not 0 <= d["A"] < 0.1:
        raise PageInvalide("vecto force_mortalite : A entre 0 et 0,1")
    _nombre(d, "B", "force_mortalite", 0, 0.1)
    _nombre(d, "c", "force_mortalite", 1, 2)
    xa, xb = d.get("xmin", 20), d["xmax"]
    if not all(isinstance(v, int) for v in (xa, xb)) or xa % 10 or xb % 10 or not 0 <= xa < xb <= 120:
        raise PageInvalide("vecto force_mortalite : xmin < xmax, entiers multiples de 10, jusqu'à 120")
    import math
    if 3 * math.log(2) / math.log(d["c"]) >= xb - xa:
        raise PageInvalide("vecto force_mortalite : trois doublements doivent tenir entre xmin et xmax")
    ages = d["ages"]
    if not isinstance(ages, list) or not 1 <= len(ages) <= 3 or any(not isinstance(v, int) or not xa <= v <= xb
                                                                     for v in ages):
        raise PageInvalide("vecto force_mortalite : ages, 1 à 3 âges entiers entre xmin et xmax")
    return 4


def esperance_aire(d: dict) -> int:
    """Petite table `l` : 3 à 9 survivants décroissants, le premier positif, le dernier nul ; `age` facultatif (entier).
    Étapes : survie ; barres ; aire ; carte."""
    _exiger(d, "l")
    l = d["l"]
    if not isinstance(l, list) or not 3 <= len(l) <= 9 or any(not isinstance(v, (int, float)) for v in l):
        raise PageInvalide("vecto esperance_aire : l, 3 à 9 nombres")
    if l[0] <= 0 or l[-1] != 0 or any(b > a for a, b in zip(l, l[1:])):
        raise PageInvalide("vecto esperance_aire : l décroissante, du premier nombre positif jusqu'à 0")
    if "age" in d and (not isinstance(d["age"], int) or d["age"] < 0):
        raise PageInvalide("vecto esperance_aire : age entier positif")
    return 4


MORTALITE = {f.__name__: f for f in (table_survie, force_mortalite, esperance_aire)}
