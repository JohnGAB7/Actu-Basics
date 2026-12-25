"""Contrôle des animations de lois_echantillon.py (lois du khi-deux, de Student et de Fisher), sans Manim.
Même contrat que catalogue.py : PageInvalide si les données sont incohérentes, sinon le nombre d'étapes."""
from __future__ import annotations

from ..pages import PageInvalide
from .catalogue import _axe, _exiger
from .densites import PARAMETRES


def _loi(loi: str, ddl, quoi: str) -> None:
    if loi not in PARAMETRES or loi == "normale":
        raise PageInvalide(f"vecto {quoi} : loi « {loi} » inconnue (khi2, student ou fisher)")
    if len(ddl) != PARAMETRES[loi] or not all(isinstance(k, int) and 1 <= k <= 200 for k in ddl):
        raise PageInvalide(f"vecto {quoi} : {PARAMETRES[loi]} degré(s) de liberté entier(s), de 1 à 200, pour la loi {loi}")


def carres_normales(d: dict) -> int:
    """Des valeurs de la loi normale centrée réduite, le carré géométrique construit sur chacune, puis leur somme (khi-deux).
    Étapes : courbe normale ; valeurs sur l'axe ; carrés ; somme."""
    _exiger(d, "valeurs")
    if not 2 <= len(d["valeurs"]) <= 4 or not all(0 < abs(z) <= 2.5 for z in d["valeurs"]):
        raise PageInvalide("vecto carres_normales : 2 à 4 valeurs non nulles, entre −2,5 et 2,5")
    return 4


def simulation_loi(d: dict) -> int:
    """Tirages d'une loi fabriquée à partir de lois normales (graine fixe) : l'histogramme se remplit, puis la densité exacte
    se pose dessus. Étapes : axes et formule ; premiers tirages ; tous les tirages ; densité."""
    _exiger(d, "loi", "ddl", "n", "graine", "axe")
    _loi(d["loi"], d["ddl"], "simulation_loi")
    _axe(d["axe"], "des valeurs")
    if not 200 <= d["n"] <= 20000:
        raise PageInvalide("vecto simulation_loi : de 200 à 20 000 tirages")
    return 4


def famille_lois(d: dict) -> int:
    """La densité se déforme quand les degrés de liberté changent. `montrer` : « moments » (espérance et variance) ou un nombre
    c (probabilité de s'éloigner de 0 de plus de c, comparée à la loi normale, pour Student).
    Étapes : une par jeu de degrés de liberté."""
    _exiger(d, "loi", "ddl", "axe", "ymax")
    _axe(d["axe"], "des valeurs")
    if not 2 <= len(d["ddl"]) <= 6:
        raise PageInvalide("vecto famille_lois : 2 à 6 jeux de degrés de liberté")
    for k in d["ddl"]:
        _loi(d["loi"], k, "famille_lois")
    if d.get("montrer", "moments") != "moments" and d["loi"] != "student":
        raise PageInvalide("vecto famille_lois : `montrer` en nombre seulement pour la loi de Student")
    return len(d["ddl"])


def lecture_quantile(d: dict) -> int:
    """Lire un quantile : la case de la table s'allume, puis se place sur la courbe avec l'aire qui reste à droite (des deux
    côtés avec `bilateral`) ; `observe` place une valeur calculée. Pour Fisher, `lignes` = second degré de liberté, `colonnes` =
    premier ; sinon `colonnes` = ordres. Étapes : courbe ; table ; aire (; valeur observée)."""
    _exiger(d, "loi", "ddl", "ordre", "lignes", "colonnes", "axe")
    _loi(d["loi"], d["ddl"], "lecture_quantile")
    _axe(d["axe"], "des valeurs")
    if not 0.5 < d["ordre"] < 1:
        raise PageInvalide("vecto lecture_quantile : ordre entre 0,5 et 1")
    fisher = d["loi"] == "fisher"
    if d["ddl"][-1] not in d["lignes"] or (d["ddl"][0] if fisher else d["ordre"]) not in d["colonnes"]:
        raise PageInvalide("vecto lecture_quantile : la case lue doit être dans la table")
    if not 2 <= len(d["lignes"]) <= 6 or not 2 <= len(d["colonnes"]) <= 4:
        raise PageInvalide("vecto lecture_quantile : 2 à 6 lignes, 2 à 4 colonnes")
    if d.get("bilateral") and d["loi"] != "student":
        raise PageInvalide("vecto lecture_quantile : `bilateral` seulement pour la loi de Student")
    if "observe" in d:
        _exiger(d["observe"], "valeur", "nom")
        if not d["axe"]["min"] <= d["observe"]["valeur"] <= d["axe"]["max"]:
            raise PageInvalide("vecto lecture_quantile : la valeur observée doit tenir sur l'axe")
        return 4
    return 3


def degres_liberte(d: dict) -> int:
    """Des écarts à la moyenne de somme nulle : tous se choisissent librement, sauf le dernier, imposé.
    Étapes : cases vides ; écarts libres ; dernier écart imposé ; bilan n − 1."""
    _exiger(d, "ecarts")
    if not 3 <= len(d["ecarts"]) <= 7 or sum(d["ecarts"]) != 0:
        raise PageInvalide("vecto degres_liberte : 3 à 7 écarts de somme nulle")
    return 4


def arbre_lois(d: dict) -> int:
    """De la loi normale aux trois lois. Étapes : normale ; khi-deux ; Student ; Fisher ; T² suit une loi de Fisher."""
    return 5


LOIS = {f.__name__: f for f in (carres_normales, simulation_loi, famille_lois, lecture_quantile, degres_liberte, arbre_lois)}
