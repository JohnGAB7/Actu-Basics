"""Contrôle des animations d'adequation.py (tests d'adéquation : khi-deux, Kolmogorov-Smirnov, QQ-plot), sans Manim.
Même contrat que catalogue.py : PageInvalide si les données sont incohérentes, sinon le nombre d'étapes."""
from __future__ import annotations

from ..pages import PageInvalide
from .catalogue import _exiger


def _textes(d: dict, cle: str, quoi: str) -> None:
    if cle in d and (not isinstance(d[cle], str) or not d[cle].strip()):
        raise PageInvalide(f"vecto {quoi} : {cle} doit être un texte non vide")


def khi2_effectifs(d: dict) -> int:
    """Effectifs observés et attendus par classe, contributions (O − E)² ÷ E, somme et décision face au seuil.
    `classes` (textes, ou {fr, en}), `observes`, `attendus` (même longueur, 2 à 6 classes, attendus ≥ 5 comme l'exige
    le test), `ddl` (entier ≥ 1), `seuil` (quantile 0,95 du khi-deux) ; `nom` / `nom_en` facultatifs (axe).
    Étapes : observés ; attendus ; contributions ; décision."""
    _exiger(d, "classes", "observes", "attendus", "ddl", "seuil")
    k = len(d["classes"])
    if not 2 <= k <= 6 or len(d["observes"]) != k or len(d["attendus"]) != k:
        raise PageInvalide("vecto khi2_effectifs : 2 à 6 classes, autant d'observés et d'attendus")
    for c in d["classes"]:
        if isinstance(c, dict):
            if set(c) != {"fr", "en"}:
                raise PageInvalide("vecto khi2_effectifs : classe {fr, en}")
        elif not isinstance(c, (str, int)):
            raise PageInvalide("vecto khi2_effectifs : classe en texte")
    if any(not isinstance(v, (int, float)) or v < 0 for v in d["observes"]):
        raise PageInvalide("vecto khi2_effectifs : observés positifs ou nuls")
    if any(not isinstance(v, (int, float)) or v < 5 for v in d["attendus"]):
        raise PageInvalide("vecto khi2_effectifs : chaque effectif attendu doit valoir au moins 5 (regrouper les classes)")
    if abs(sum(d["observes"]) - sum(d["attendus"])) > 0.05 * k:
        raise PageInvalide("vecto khi2_effectifs : observés et attendus doivent avoir le même total")
    if not isinstance(d["ddl"], int) or not 1 <= d["ddl"] <= k - 1:
        raise PageInvalide("vecto khi2_effectifs : ddl entier entre 1 et le nombre de classes moins un")
    if not isinstance(d["seuil"], (int, float)) or d["seuil"] <= 0:
        raise PageInvalide("vecto khi2_effectifs : seuil positif")
    _textes(d, "nom", "khi2_effectifs")
    _textes(d, "nom_en", "khi2_effectifs")
    return 4


def _montants(d: dict, quoi: str) -> None:
    v = d["valeurs"]
    if not isinstance(v, list) or not 3 <= len(v) <= 30 or any(not isinstance(x, (int, float)) or x <= 0 for x in v):
        raise PageInvalide(f"vecto {quoi} : valeurs, 3 à 30 montants positifs")
    if not isinstance(d["theta"], (int, float)) or d["theta"] <= 0:
        raise PageInvalide(f"vecto {quoi} : theta (moyenne de l'exponentielle) positif")


def ecart_ks(d: dict) -> int:
    """Fonction de répartition empirique face à une exponentielle de moyenne `theta`, plus grand écart D et décision
    face au `seuil` (valeur critique à 5 % pour n montants). `xmax` facultatif (au-delà du plus grand montant),
    `nom` / `nom_en` facultatifs. Étapes : courbe ; escalier ; écart ; décision."""
    _exiger(d, "valeurs", "theta", "seuil")
    _montants(d, "ecart_ks")
    if not isinstance(d["seuil"], (int, float)) or not 0 < d["seuil"] < 1:
        raise PageInvalide("vecto ecart_ks : seuil entre 0 et 1")
    if "xmax" in d and d["xmax"] <= max(d["valeurs"]):
        raise PageInvalide("vecto ecart_ks : xmax au-delà du plus grand montant")
    _textes(d, "nom", "ecart_ks")
    _textes(d, "nom_en", "ecart_ks")
    return 4


def qq_plot(d: dict) -> int:
    """Montants triés face aux quantiles d'une exponentielle de moyenne `theta`, diagonale, extrêmes signalés.
    `max` facultatif (bord commun des deux axes). Étapes : axes et diagonale ; points ; extrêmes."""
    _exiger(d, "valeurs", "theta")
    _montants(d, "qq_plot")
    if "max" in d and d["max"] <= max(d["valeurs"]):
        raise PageInvalide("vecto qq_plot : max au-delà du plus grand montant")
    return 3


ADEQUATION = {f.__name__: f for f in (khi2_effectifs, ecart_ks, qq_plot)}
