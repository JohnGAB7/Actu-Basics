"""Animations vectorielles disponibles : contrôle des données de la fiche et nombre d'étapes (côté moteur, sans
Manim). Le dessin lui-même est dans animations.py (côté Manim). Chaque fonction lève PageInvalide si les données
sont incohérentes et renvoie le nombre d'étapes, c'est-à-dire d'instants à caler sur la voix."""
from __future__ import annotations

import math
from fractions import Fraction

from ..pages import PageInvalide


def _exiger(d: dict, *cles):
    for c in cles:
        if c not in d:
            raise PageInvalide(f"vecto : donnée « {c} » manquante")


def _axe(ax: dict, nom: str):
    _exiger(ax, "min", "max", "pas")
    n = (ax["max"] - ax["min"]) / ax["pas"]
    if ax["max"] <= ax["min"] or ax["pas"] <= 0 or abs(n - round(n)) > 1e-9 or round(n) > 12:
        raise PageInvalide(f"vecto : axe {nom} invalide (min < max, (max − min) multiple du pas, 12 repères au plus)")


def axe_tronque(d: dict) -> int:
    """Barres sur un axe qui ne part pas de zéro ; avec `vers_zero`, l'axe redescend ensuite jusqu'à zéro.
    Étapes : axes ; barres ; rapport visible ; [axe ramené à zéro ; vraie évolution]."""
    _exiger(d, "abscisses", "valeurs", "tronque")
    if len(d["abscisses"]) != len(d["valeurs"]) or not 2 <= len(d["valeurs"]) <= 6:
        raise PageInvalide("vecto axe_tronque : 2 à 6 barres, autant d'abscisses que de valeurs")
    _axe(d["tronque"], "tronqué")
    if not all(d["tronque"]["min"] <= v <= d["tronque"]["max"] for v in d["valeurs"]):
        raise PageInvalide("vecto axe_tronque : valeurs hors de l'axe tronqué")
    if d.get("vers_zero"):
        _axe(d["vers_zero"], "à zéro")
        if d["vers_zero"]["min"] != 0 or max(d["valeurs"]) > d["vers_zero"]["max"]:
            raise PageInvalide("vecto axe_tronque : l'axe final part de 0 et contient les valeurs")
        return 5
    return 3


def double_echelle(d: dict) -> int:
    """Deux séries, chacune sur son axe (gauche, droite) ; avec `indice`, les deux sont ramenées à une base 100 sur
    un seul axe. Étapes : série gauche ; série droite ; croisement ; [passage en indice ; conclusion]."""
    _exiger(d, "abscisses", "gauche", "droite")
    for cote in ("gauche", "droite"):
        s = d[cote]
        _exiger(s, "valeurs")
        _axe(s, cote)
        if len(s["valeurs"]) != len(d["abscisses"]):
            raise PageInvalide("vecto double_echelle : autant de valeurs que d'abscisses")
        if not all(s["min"] <= v <= s["max"] for v in s["valeurs"]):
            raise PageInvalide(f"vecto double_echelle : valeur hors de l'axe {cote}")
    if d.get("indice"):
        _axe(d["indice"], "indice")
        for cote in ("gauche", "droite"):
            v = d[cote]["valeurs"]
            for x in v:
                i = 100 * x / v[0]
                if not d["indice"]["min"] <= i <= d["indice"]["max"]:
                    raise PageInvalide("vecto double_echelle : indice hors de l'axe indice")
        return 5
    return 3


def surface(d: dict) -> int:
    """Une valeur multipliée par k (entier 2 à 4) : carré au côté × k (aire × k², petits carrés un à un), puis carré
    juste (côté × racine de k). Étapes : petit carré ; carré trompeur ; carré juste."""
    _exiger(d, "valeurs", "etiquettes")
    v1, v2 = d["valeurs"]
    k = v2 / v1
    if v1 <= 0 or abs(k - round(k)) > 1e-9 or not 2 <= round(k) <= 4:
        raise PageInvalide("vecto surface : la seconde valeur est 2, 3 ou 4 fois la première")
    return 3


def puissances_10(d: dict) -> int:
    """La virgule saute de chiffre en chiffre pour écrire un nombre en notation scientifique. `nombres` : 1 ou 2
    nombres écrits en chiffres (texte, point décimal). Étapes : une par nombre, puis le récapitulatif."""
    _exiger(d, "nombres")
    if not 1 <= len(d["nombres"]) <= 2:
        raise PageInvalide("vecto puissances_10 : 1 ou 2 nombres")
    for n in d["nombres"]:
        x = float(n)
        if x <= 0 or "e" in str(n).lower():
            raise PageInvalide("vecto puissances_10 : nombre positif écrit en chiffres")
    return len(d["nombres"]) + 1


def somme(d: dict) -> int:
    """Développer Σ x_i, remplacer par les valeurs, total, puis la moyenne. Étapes : Σ développée ; valeurs et
    total ; moyenne ; carte résultat."""
    _exiger(d, "valeurs")
    if not 2 <= len(d["valeurs"]) <= 7:
        raise PageInvalide("vecto somme : 2 à 7 valeurs")
    return 4


def ecarts_moyenne(d: dict) -> int:
    """Preuve en image que la somme des écarts à la moyenne est nulle. Étapes : points et moyenne ; écarts ;
    écarts empilés (au-dessus contre au-dessous) ; égalité."""
    _exiger(d, "valeurs")
    v = d["valeurs"]
    if not 2 <= len(v) <= 8:
        raise PageInvalide("vecto ecarts_moyenne : 2 à 8 valeurs")
    m = sum(v) / len(v)
    if abs(m - round(m, 2)) > 1e-9:
        raise PageInvalide("vecto ecarts_moyenne : moyenne à deux décimales au plus")
    return 4


def fraction_grille(d: dict) -> int:
    """Une fraction a/b dessinée par b cases dont a colorées, regroupées par le pgcd pour la simplifier, puis
    décimal et pourcentage. Étapes : grille ; regroupement ; fraction simplifiée ; décimal et pourcentage."""
    _exiger(d, "numerateur", "denominateur")
    a, b = d["numerateur"], d["denominateur"]
    if not (isinstance(a, int) and isinstance(b, int) and 0 < a < b <= 40):
        raise PageInvalide("vecto fraction_grille : entiers 0 < a < b ≤ 40")
    if math.gcd(a, b) == 1:
        raise PageInvalide("vecto fraction_grille : fraction déjà irréductible")
    return 4


def histogramme(d: dict) -> int:
    """De la table de fréquences à l'histogramme (classes d'amplitude égale) puis polygone des effectifs.
    Étapes : table ; axes ; barres (une par classe) ; polygone et lecture de la forme."""
    _exiger(d, "bornes", "effectifs")
    b, n = d["bornes"], d["effectifs"]
    if len(b) != len(n) + 1 or not 2 <= len(n) <= 8 or any(b[i + 1] <= b[i] for i in range(len(n))):
        raise PageInvalide("vecto histogramme : bornes croissantes, une de plus que d'effectifs (2 à 8 classes)")
    if len({round(b[i + 1] - b[i], 9) for i in range(len(n))}) != 1:
        raise PageInvalide("vecto histogramme : classes d'amplitude égale")
    return 4


def rang_quantile(p, n: int) -> tuple[int, int]:
    """Rangs (à partir de 1) des valeurs rangées qui donnent le quantile d'ordre p : (k, k) avec k = ⌈np⌉ si np
    n'est pas entier, (np, np + 1), à moyenner, sinon. Même règle que la médiane de la vidéo 7."""
    np_ = Fraction(str(p)) * n
    if np_.denominator == 1:
        return int(np_), int(np_) + 1
    k = math.ceil(np_)
    return k, k


def quantile(valeurs, p) -> float:
    """Quantile d'ordre p d'une série, avec la règle de rang_quantile."""
    v = sorted(valeurs)
    i, j = rang_quantile(p, len(v))
    return (v[i - 1] + v[j - 1]) / 2


def _ordre(p):
    if not isinstance(p, (int, float)) or not 0 < p < 1:
        raise PageInvalide("vecto : l'ordre d'un quantile est strictement entre 0 et 1")


def quantiles_rangs(d: dict) -> int:
    """Des valeurs en désordre se rangent, reçoivent leur rang, puis chaque quantile est lu à son rang (np arrondi
    au-dessus, ou moyenne de deux voisines si np est entier). `quantiles` : [{ordre, nom}], nom en mathtext.
    Étapes : valeurs observées ; valeurs rangées et rangs ; une par quantile."""
    _exiger(d, "valeurs", "quantiles")
    if not 4 <= len(d["valeurs"]) <= 15 or not 1 <= len(d["quantiles"]) <= 3:
        raise PageInvalide("vecto quantiles_rangs : 4 à 15 valeurs, 1 à 3 quantiles")
    for q in d["quantiles"]:
        _exiger(q, "ordre", "nom")
        _ordre(q["ordre"])
    return 2 + len(d["quantiles"])


def quantile_cumule(d: dict) -> int:
    """Polygone des fréquences cumulées et lecture d'un quantile par interpolation dans sa classe. Étapes : axes et
    polygone ; droite horizontale à la hauteur p ; descente vers l'axe ; calcul de l'interpolation."""
    _exiger(d, "bornes", "effectifs", "ordre", "nom")
    b, n = d["bornes"], d["effectifs"]
    if len(b) != len(n) + 1 or not 2 <= len(n) <= 8 or any(b[i + 1] <= b[i] for i in range(len(n))) or min(n) <= 0:
        raise PageInvalide("vecto quantile_cumule : bornes croissantes, une de plus que d'effectifs positifs (2 à 8)")
    _ordre(d["ordre"])
    return 4


def dispersion(d: dict) -> int:
    """Étendue et écart interquartile d'une même série sur un axe ; avec `glisse` (nouvelle plus grande valeur), le
    maximum s'éloigne : l'étendue s'étire, l'écart interquartile ne bouge pas.
    Étapes : axe et valeurs ; étendue ; écart interquartile ; [valeur qui glisse]."""
    _exiger(d, "valeurs", "axe")
    _axe(d["axe"], "des valeurs")
    v = list(d["valeurs"]) + ([d["glisse"]] if "glisse" in d else [])
    if not 4 <= len(d["valeurs"]) <= 15 or not all(d["axe"]["min"] <= x <= d["axe"]["max"] for x in v):
        raise PageInvalide("vecto dispersion : 4 à 15 valeurs, toutes sur l'axe")
    if "glisse" in d:
        if d["glisse"] <= max(d["valeurs"]):
            raise PageInvalide("vecto dispersion : la valeur qui glisse devient plus grande que toutes les autres")
        return 4
    return 3


def boite_moustaches(d: dict) -> int:
    """Une série : la boîte à moustaches se construit à partir des points. Étapes : axe et points ; boîte (quartiles
    et médiane) ; limites à 1,5 écart interquartile ; moustaches et valeurs atypiques.
    Deux séries : les deux boîtes sur le même axe. Étapes : première ; seconde ; écarts interquartiles comparés."""
    _exiger(d, "series", "axe")
    _axe(d["axe"], "des valeurs")
    if not 1 <= len(d["series"]) <= 2:
        raise PageInvalide("vecto boite_moustaches : une ou deux séries")
    for s in d["series"]:
        _exiger(s, "nom", "valeurs")
        if not 4 <= len(s["valeurs"]) <= 20 or not all(d["axe"]["min"] <= x <= d["axe"]["max"] for x in s["valeurs"]):
            raise PageInvalide("vecto boite_moustaches : 4 à 20 valeurs par série, toutes sur l'axe")
    return 4 if len(d["series"]) == 1 else 3


def mediane_moyenne(d: dict) -> int:
    """Valeurs rangées avec leur rang ; médiane (extrêmes barrés deux à deux) ; moyenne comme point d'équilibre ;
    puis, avec `aberrante` (nouvelle plus grande valeur), la moyenne glisse et la médiane reste. Étapes : 4."""
    _exiger(d, "valeurs")
    v = d["valeurs"]
    if not 3 <= len(v) <= 9 or not all(isinstance(x, (int, float)) for x in v):
        raise PageInvalide("vecto mediane_moyenne : 3 à 9 nombres")
    s = sorted(v)
    ab = d.get("aberrante")
    if ab is not None and (not isinstance(ab, (int, float)) or ab <= s[-1]):
        raise PageInvalide("vecto mediane_moyenne : aberrante plus grande que la plus grande valeur")
    for m in (sum(v) / len(v), (sum(s[:-1]) + ab) / len(v) if ab is not None else 0.0):
        if abs(m - round(m, 2)) > 1e-9:
            raise PageInvalide("vecto mediane_moyenne : moyennes à deux décimales au plus")
    return 4


ANIMATIONS = {f.__name__: f for f in (axe_tronque, double_echelle, surface, puissances_10, somme, ecarts_moyenne,
                                      fraction_grille, histogramme, quantiles_rangs, quantile_cumule,
                                      dispersion, boite_moustaches, mediane_moyenne)}


# ---------------------------------------------------------------- nuages de points et corrélation (vidéo 13)
def correlation(points) -> float:
    """Coefficient de corrélation linéaire r = cov(x, y) / (σx σy), division par n (r est le même avec n − 1)."""
    n = len(points)
    mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    sxy = sum((x - mx) * (y - my) for x, y in points)
    sxx, syy = sum((x - mx) ** 2 for x, _ in points), sum((y - my) ** 2 for _, y in points)
    if sxx == 0 or syy == 0:
        raise PageInvalide("vecto : corrélation non définie, une des deux variables est constante")
    return sxy / math.sqrt(sxx * syy)


def _nuage(d: dict, mini: int, maxi: int):
    _exiger(d, "points", "axe_x", "axe_y", "nom_x", "nom_y")
    _axe(d["axe_x"], "des abscisses")
    _axe(d["axe_y"], "des ordonnées")
    if not mini <= len(d["points"]) <= maxi or any(len(p) != 2 for p in d["points"]):
        raise PageInvalide(f"vecto : nuage de {mini} à {maxi} points [x, y]")
    for x, y in d["points"]:
        if not (d["axe_x"]["min"] <= x <= d["axe_x"]["max"] and d["axe_y"]["min"] <= y <= d["axe_y"]["max"]):
            raise PageInvalide("vecto : point hors des axes")


def nuage_points(d: dict) -> int:
    """Nuage de points tracé un à un. Étapes : axes ; points ; puis, si demandés : `moyen: true` (point moyen G) ;
    `sens` {forme: allonge | courbe, texte} (contour du nuage ou courbe, avec sa lecture) ; `r: true` (coefficient
    de corrélation calculé). `repere` : numéro (à partir de 0) du point dont on lit d'abord les coordonnées."""
    _nuage(d, 4, 30)
    if "sens" in d:
        _exiger(d["sens"], "forme", "texte")
        if d["sens"]["forme"] not in ("allonge", "courbe"):
            raise PageInvalide("vecto nuage_points : forme « allonge » ou « courbe »")
    if "repere" in d and not 0 <= d["repere"] < len(d["points"]):
        raise PageInvalide("vecto nuage_points : repère inconnu")
    if d.get("r"):
        correlation(d["points"])
    return 2 + bool(d.get("moyen")) + ("sens" in d) + bool(d.get("r"))


def covariance_rectangles(d: dict) -> int:
    """La covariance en image : chaque point forme avec le point moyen un rectangle d'aire signée. Étapes : points et
    point moyen ; quatre quartiers et leurs signes ; rectangles et produits un à un ; somme et covariance."""
    _nuage(d, 4, 6)
    return 4


def correlation_curseur(d: dict) -> int:
    """Un même nuage se resserre, s'étale ou bascule quand r change (construit pour avoir exactement ce r).
    `valeurs` : r successifs ; `textes` : une lecture par valeur. Étapes : une par valeur."""
    _exiger(d, "valeurs", "textes")
    if not 2 <= len(d["valeurs"]) <= 6 or len(d["textes"]) != len(d["valeurs"]):
        raise PageInvalide("vecto correlation_curseur : 2 à 6 valeurs, autant de textes")
    if not all(-1 <= r <= 1 for r in d["valeurs"]):
        raise PageInvalide("vecto correlation_curseur : r est compris entre −1 et 1")
    return len(d["valeurs"])


def point_isole(d: dict) -> int:
    """Le dernier point du nuage s'éloigne jusqu'à `vers` et r, recalculé en direct, change. Étapes : axes et points ;
    r de départ ; le point s'éloigne."""
    _nuage(d, 4, 12)
    _exiger(d, "vers")
    _nuage({**d, "points": d["points"][:-1] + [d["vers"]]}, 4, 12)
    correlation(d["points"])
    return 3


ANIMATIONS.update({f.__name__: f for f in (nuage_points, covariance_rectangles, correlation_curseur, point_isole)})
