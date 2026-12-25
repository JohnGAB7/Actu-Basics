"""Contrôle des animations de temps.py (évolutions, indices, panier, moyenne mobile), sans Manim.
Même contrat que catalogue.py : PageInvalide si les données sont incohérentes, sinon le nombre d'étapes."""
from __future__ import annotations

from ..pages import PageInvalide
from .catalogue import _axe, _exiger


def poids_mobile(ordre: int) -> list[float]:
    """Poids d'une moyenne mobile centrée, à diviser par l'ordre : tous égaux si l'ordre est impair ; ordre pair :
    une valeur de plus, et les deux du bord comptent pour moitié."""
    if ordre % 2:
        return [1.0] * ordre
    return [0.5] + [1.0] * (ordre - 1) + [0.5]


def moyennes_mobiles(valeurs, ordre: int) -> list[float]:
    w = poids_mobile(ordre)
    return [sum(p * valeurs[i + j] for j, p in enumerate(w)) / ordre for i in range(len(valeurs) - len(w) + 1)]


def _serie(d: dict, valeurs, nom: str, mini: int, maxi: int):
    if len(valeurs) != len(d["dates"]) or not mini <= len(valeurs) <= maxi:
        raise PageInvalide(f"vecto {nom} : {mini} à {maxi} valeurs, autant que de dates")
    if not all(isinstance(v, (int, float)) and v > 0 for v in valeurs):
        raise PageInvalide(f"vecto {nom} : valeurs strictement positives")


def _dans_axe(axe: dict, valeurs, nom: str):
    if not all(axe["min"] <= v <= axe["max"] for v in valeurs):
        raise PageInvalide(f"vecto {nom} : valeur hors de l'axe")


def chaine_evolutions(d: dict) -> int:
    """Une série, le coefficient multiplicateur de chaque période, leur produit, puis le chemin à taux constant qui
    relie les mêmes extrémités. Étapes : série ; coefficients ; évolution globale ; taux moyen."""
    _exiger(d, "dates", "valeurs", "axe")
    _serie(d, d["valeurs"], "chaine_evolutions", 3, 5)
    _axe(d["axe"], "des valeurs")
    _dans_axe(d["axe"], d["valeurs"], "chaine_evolutions")
    return 4


def indices_base(d: dict) -> int:
    """Deux séries en indice base 100 à la première date, puis la base glisse vers la date de rang `nouvelle_base`.
    Étapes : courbes ; lecture des derniers indices ; changement de base ; évolution inchangée entre deux dates."""
    _exiger(d, "dates", "series", "axe", "nouvelle_base")
    _axe(d["axe"], "des indices")
    if len(d["series"]) != 2:
        raise PageInvalide("vecto indices_base : deux séries")
    b = d["nouvelle_base"]
    if not isinstance(b, int) or not 0 < b < len(d["dates"]) - 1:
        raise PageInvalide("vecto indices_base : nouvelle_base entre la deuxième date et l'avant-dernière")
    if d.get("serie_lue", 0) not in (0, 1):
        raise PageInvalide("vecto indices_base : serie_lue vaut 0 ou 1")
    for s in d["series"]:
        _exiger(s, "nom", "valeurs")
        v = s["valeurs"]
        _serie(d, v, "indices_base", 3, 8)
        _dans_axe(d["axe"], [100 * x / v[r] for r in (0, b) for x in v], "indices_base")
    return 4


def panier_prix(d: dict) -> int:
    """Le coût d'un panier en barres empilées : mêmes quantités aux deux prix (Laspeyres), puis, si chaque bien donne
    `q1`, les quantités récentes aux deux prix (Paasche). Étapes : prix de base ; prix récents ; L ; [P]."""
    _exiger(d, "dates", "biens")
    if len(d["dates"]) != 2 or not 2 <= len(d["biens"]) <= 4:
        raise PageInvalide("vecto panier_prix : deux dates et 2 à 4 biens")
    avec = [("q1" in b) for b in d["biens"]]
    if any(avec) and not all(avec):
        raise PageInvalide("vecto panier_prix : q1 pour tous les biens ou pour aucun")
    for b in d["biens"]:
        _exiger(b, "nom", "p0", "p1", "q0")
        if not all(b[c] > 0 for c in ("p0", "p1", "q0", "q1") if c in b):
            raise PageInvalide("vecto panier_prix : prix et quantités strictement positifs")
    return 4 if all(avec) else 3


def moyenne_mobile(d: dict) -> int:
    """La fenêtre glisse sur la série et laisse un point à chaque arrêt (ordre pair : moyenne centrée, bords pour
    moitié). Étapes : série ; première fenêtre ; glissement ; courbe lissée et dates sans moyenne."""
    _exiger(d, "dates", "valeurs", "ordre", "axe")
    k = d["ordre"]
    if not isinstance(k, int) or not 2 <= k <= 7:
        raise PageInvalide("vecto moyenne_mobile : ordre entier de 2 à 7")
    _serie(d, d["valeurs"], "moyenne_mobile", len(poids_mobile(k)) + 2, 16)
    _axe(d["axe"], "des valeurs")
    _dans_axe(d["axe"], d["valeurs"], "moyenne_mobile")
    return 4


TEMPS = {f.__name__: f for f in (chaine_evolutions, indices_base, panier_prix, moyenne_mobile)}
