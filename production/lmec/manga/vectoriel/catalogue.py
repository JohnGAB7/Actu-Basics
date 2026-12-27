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


# ---------------------------------------------------------------- probabilités (Parcours probabilités, vidéo 1)
OPERATIONS = ("contraire_A", "contraire_B", "inter", "union")


def evenements(d: dict) -> int:
    """Univers Ω dessiné en jetons, événement A puis B colorés, puis une étape par opération (contraire de A ou de
    B, intersection, union) dont la partie est calculée par le moteur. Étapes : Ω ; A ; B ; une par opération."""
    _exiger(d, "issues", "A", "B")
    issues = [str(x) for x in d["issues"]]
    if not 2 <= len(issues) <= 12 or len(set(issues)) != len(issues):
        raise PageInvalide("vecto evenements : 2 à 12 issues, toutes différentes")
    for nom in ("A", "B"):
        partie = [str(x) for x in d[nom]]
        if not partie or len(set(partie)) != len(partie) or not set(partie) <= set(issues):
            raise PageInvalide(f"vecto evenements : {nom} doit être une partie non vide de Ω, sans doublon")
    ops = d.get("operations", ["contraire_A", "inter", "union"])
    if not 1 <= len(ops) <= 4 or any(o not in OPERATIONS for o in ops):
        raise PageInvalide(f"vecto evenements : 1 à 4 opérations parmi {', '.join(OPERATIONS)}")
    return 3 + len(ops)


CONDITIONS_DES = ("somme", "somme_min", "somme_max", "double")


def issues_deux_des(condition: dict) -> list:
    """Couples (dé 1, dé 2) qui réalisent la condition (une seule clé de CONDITIONS_DES)."""
    (cle, v), = condition.items()
    test = {"somme": lambda i, j: i + j == v, "somme_min": lambda i, j: i + j >= v,
            "somme_max": lambda i, j: i + j <= v, "double": lambda i, j: (i == j) == bool(v)}[cle]
    return [(i, j) for i in range(1, 7) for j in range(1, 7) if test(i, j)]


def deux_des(d: dict) -> int:
    """Les 36 issues équiprobables de deux dés (grille 6 × 6, somme dans chaque case), les cases de l'événement
    surlignées une à une, puis P = k/36 simplifiée ; avec `contraire: true`, les autres cases et 1 − P.
    Étapes : grille ; cases de l'événement ; probabilité (; contraire)."""
    _exiger(d, "condition")
    c = d["condition"]
    if not isinstance(c, dict) or len(c) != 1 or next(iter(c)) not in CONDITIONS_DES:
        raise PageInvalide(f"vecto deux_des : condition = une clé parmi {', '.join(CONDITIONS_DES)}")
    k = len(issues_deux_des(c))
    if not 0 < k < 36:
        raise PageInvalide("vecto deux_des : l'événement doit contenir entre 1 et 35 issues")
    return 4 if d.get("contraire") else 3


def frequence(d: dict) -> int:
    """Fréquence de « pile » (probabilité p) au fil de n lancers simulés (graine fixe, rejouable) sur une échelle
    logarithmique : elle saute au début puis se stabilise près de p. Étapes : axes et droite p ; les 10 premiers
    lancers ; jusqu'à n ; lecture."""
    _exiger(d, "p", "n")
    if not 0 < d["p"] < 1 or not isinstance(d["n"], int) or not 100 <= d["n"] <= 10000:
        raise PageInvalide("vecto frequence : 0 < p < 1 et n entier de 100 à 10 000")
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


def portefeuille(d: dict) -> int:
    """Un portefeuille de n contrats en 100 cases, p % sinistrés, coût attendu, prime pure p × C (avec `franchise` :
    p × (C − d)). Étapes : grille ; sinistres attendus ; coût attendu ; prime pure."""
    _exiger(d, "contrats", "probabilite", "cout")
    n, p, c = d["contrats"], d["probabilite"], d["cout"]
    if not (isinstance(n, int) and n % 100 == 0 and 100 <= n <= 1_000_000):
        raise PageInvalide("vecto portefeuille : contrats multiple de 100 (100 à 1 000 000)")
    if not (isinstance(p, int) and 1 <= p <= 30):
        raise PageInvalide("vecto portefeuille : probabilite en pour cent entier (1 à 30)")
    if c <= 0 or (d.get("franchise") is not None and not 0 < d["franchise"] < c):
        raise PageInvalide("vecto portefeuille : coût positif, franchise entre 0 et le coût")
    return 4


def croissance(d: dict) -> int:
    """Un capital placé n années : barres de l'intérêt simple puis de l'intérêt composé, année par année, et
    l'écart final. Étapes : axes ; intérêt simple ; intérêt composé ; écart."""
    _exiger(d, "capital", "taux", "annees")
    c, i, n = d["capital"], d["taux"], d["annees"]
    if not (isinstance(c, (int, float)) and 0 < c <= 1_000_000):
        raise PageInvalide("vecto croissance : capital entre 0 et 1 000 000")
    if not (isinstance(i, (int, float)) and 0.5 <= i <= 25):
        raise PageInvalide("vecto croissance : taux en pour cent (0,5 à 25)")
    if not (isinstance(n, int) and 2 <= n <= 10):
        raise PageInvalide("vecto croissance : annees entier de 2 à 10")
    return 4


def fractionnement(d: dict) -> int:
    """Un taux nominal capitalisé m fois par an (1 à 4 valeurs de m), puis la limite continue.
    Étapes : axes et formule ; un escalier par m ; courbe continue."""
    _exiger(d, "taux", "frequences")
    i, f = d["taux"], d["frequences"]
    if not (isinstance(i, (int, float)) and 0.5 <= i <= 25):
        raise PageInvalide("vecto fractionnement : taux nominal en pour cent (0,5 à 25)")
    if not (isinstance(f, list) and 1 <= len(f) <= 4 and all(isinstance(m, int) and 1 <= m <= 365 for m in f)
            and f == sorted(set(f))):
        raise PageInvalide("vecto fractionnement : frequences = 1 à 4 entiers croissants de 1 à 365")
    return len(f) + 2


def perpetuite(d: dict) -> int:
    """Une perpétuité (croissante si « croissance » est donnée) : sommes actualisées cumulées sur « annees » ans,
    puis la limite C/(i − g). Étapes : axes ; barres ; limite."""
    _exiger(d, "montant", "taux", "annees")
    c, i, n, g = d["montant"], d["taux"], d["annees"], d.get("croissance", 0)
    if not (isinstance(c, (int, float)) and 0 < c <= 1_000_000):
        raise PageInvalide("vecto perpetuite : montant entre 0 et 1 000 000")
    if not (isinstance(i, (int, float)) and 0.5 <= i <= 25):
        raise PageInvalide("vecto perpetuite : taux en pour cent (0,5 à 25)")
    if not (isinstance(g, (int, float)) and -50 < g < i):
        raise PageInvalide("vecto perpetuite : croissance en pour cent, strictement inférieure au taux")
    if not (isinstance(n, int) and 10 <= n <= 80):
        raise PageInvalide("vecto perpetuite : annees entier de 10 à 80")
    return 3


def amortissement(d: dict) -> int:
    """Un prêt remboursé par échéances constantes : part des intérêts et du capital dans chaque échéance.
    Étapes : axes et échéance ; intérêts ; capital ; total des intérêts."""
    _exiger(d, "capital", "taux", "annees")
    c, i, n = d["capital"], d["taux"], d["annees"]
    if not (isinstance(c, (int, float)) and 0 < c <= 10_000_000):
        raise PageInvalide("vecto amortissement : capital entre 0 et 10 000 000")
    if not (isinstance(i, (int, float)) and 0.5 <= i <= 25):
        raise PageInvalide("vecto amortissement : taux en pour cent (0,5 à 25)")
    if not (isinstance(n, int) and 2 <= n <= 12):
        raise PageInvalide("vecto amortissement : annees entier de 2 à 12")
    return 4


def prix_rendement(d: dict) -> int:
    """Prix d'une obligation selon le rendement : courbe, points aux rendements donnés, tangente.
    Étapes : axes ; courbe et pair ; points ; tangente."""
    _exiger(d, "nominal", "coupon", "annees", "rendements")
    f, q, n, r = d["nominal"], d["coupon"], d["annees"], d["rendements"]
    if not (isinstance(f, (int, float)) and 0 < f <= 1_000_000):
        raise PageInvalide("vecto prix_rendement : nominal entre 0 et 1 000 000")
    if not (isinstance(q, (int, float)) and 0 <= q <= 20):
        raise PageInvalide("vecto prix_rendement : coupon en pour cent du nominal (0 à 20)")
    if not (isinstance(n, int) and 1 <= n <= 30):
        raise PageInvalide("vecto prix_rendement : annees entier de 1 à 30")
    if not (isinstance(r, list) and 1 <= len(r) <= 3 and all(isinstance(x, (int, float)) and 0.5 <= x <= 20 for x in r)
            and r == sorted(set(r))):
        raise PageInvalide("vecto prix_rendement : rendements = 1 à 3 taux croissants en pour cent (0,5 à 20)")
    return 4


def actualisation(d: dict) -> int:
    """Des montants futurs sur une frise, ramenés à la date 0 par v^t, puis additionnés.
    Étapes : frise et montants ; facteur v ; une flèche par montant ; valeur actuelle totale."""
    _exiger(d, "taux", "flux")
    i, flux = d["taux"], d["flux"]
    if not (isinstance(i, (int, float)) and 0.5 <= i <= 25):
        raise PageInvalide("vecto actualisation : taux en pour cent (0,5 à 25)")
    if not (isinstance(flux, list) and 1 <= len(flux) <= 5):
        raise PageInvalide("vecto actualisation : 1 à 5 flux [date, montant]")
    dates = []
    for f in flux:
        if not (isinstance(f, list) and len(f) == 2 and isinstance(f[0], int) and 0 <= f[0] <= 10 and f[1] > 0):
            raise PageInvalide("vecto actualisation : chaque flux est [date entière de 0 à 10, montant positif]")
        dates.append(f[0])
    if dates != sorted(set(dates)):
        raise PageInvalide("vecto actualisation : dates croissantes et distinctes")
    return 4


def arbre_bayes(d: dict) -> int:
    """Arbre de probabilités à deux niveaux (classes de risque, puis événement), probabilité totale et Bayes.
    Étapes : poids des classes ; taux de l'événement ; produits et probabilité totale ; Bayes pour la classe cible."""
    _exiger(d, "classes", "evenement")
    cl = d["classes"]
    if not (isinstance(cl, list) and 2 <= len(cl) <= 3):
        raise PageInvalide("vecto arbre_bayes : 2 ou 3 classes")
    for c in cl:
        if not (isinstance(c, dict) and {"nom", "court", "poids", "taux"} <= set(c)):
            raise PageInvalide("vecto arbre_bayes : chaque classe a nom, court (une lettre), poids et taux (en %)")
        if not (isinstance(c["poids"], (int, float)) and 0 < c["poids"] < 100):
            raise PageInvalide("vecto arbre_bayes : poids en pour cent, entre 0 et 100")
        if not (isinstance(c["taux"], (int, float)) and 0 < c["taux"] < 100):
            raise PageInvalide("vecto arbre_bayes : taux en pour cent, entre 0 et 100")
    if abs(sum(c["poids"] for c in cl) - 100) > 1e-9:
        raise PageInvalide("vecto arbre_bayes : les poids des classes forment une partition (somme 100 %)")
    if not (isinstance(d.get("cible", 0), int) and 0 <= d.get("cible", 0) < len(cl)):
        raise PageInvalide("vecto arbre_bayes : cible = indice d'une classe")
    return 4


def binomiale_poisson(d: dict) -> int:
    """Binomiale (n, p en %) et Poisson de moyenne n p, barres pour k = 0 … kmax.
    Étapes : axes ; binomiale ; Poisson ; comparaison de P(0) et P(au moins 1)."""
    _exiger(d, "n", "p")
    n, p, km = d["n"], d["p"], d.get("kmax", 5)
    if not (isinstance(n, int) and 1 <= n <= 200):
        raise PageInvalide("vecto binomiale_poisson : n entier entre 1 et 200")
    if not 0 < p < 100:
        raise PageInvalide("vecto binomiale_poisson : p en %, strictement entre 0 et 100")
    if not (isinstance(km, int) and 2 <= km <= min(8, n)):
        raise PageInvalide("vecto binomiale_poisson : kmax entier entre 2 et 8 (et au plus n)")
    return 4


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


def densite_survie(d: dict) -> int:
    """Densité exponentielle de moyenne `moyenne`, aire au-delà de `seuil` ; avec `pareto` {theta, alpha > 1},
    densité de Pareto (Lomax) et carte de comparaison au-delà de `seuil_queue` ; sinon carte du quantile au
    `niveau` (en %). Étapes : axes et densité ; aire = probabilité de dépassement ; (Pareto ;) carte."""
    _exiger(d, "moyenne", "seuil")
    th, s = d["moyenne"], d["seuil"]
    xm = d.get("xmax", 4 * th if d.get("pareto") else max(4 * th, -1.15 * th * math.log(1 - d.get("niveau", 99) / 100)))
    if not (isinstance(th, (int, float)) and 0 < th <= 10_000_000):
        raise PageInvalide("vecto densite_survie : moyenne positive (au plus 10 000 000)")
    if not (isinstance(xm, (int, float)) and 0 < s < xm):
        raise PageInvalide("vecto densite_survie : seuil entre 0 et xmax")
    par = d.get("pareto")
    if par is None:
        if not 50 <= d.get("niveau", 99) < 100:
            raise PageInvalide("vecto densite_survie : niveau en %, de 50 à moins de 100")
        return 3
    if not (isinstance(par, dict) and par.get("theta", 0) > 0 and par.get("alpha", 0) > 1):
        raise PageInvalide("vecto densite_survie : pareto = {theta > 0, alpha > 1}")
    if not d.get("seuil_queue", 10 * th) > s:
        raise PageInvalide("vecto densite_survie : seuil_queue supérieur au seuil")
    return 4


def grands_nombres(d: dict) -> int:
    """Coût moyen par contrat observé quand n grandit (abscisse logarithmique), entonnoir p c ± 2 sigma / racine de n,
    carte des écarts-types de la moyenne. `probabilite` en %, `cout`, `n` (puissance de 10, 100 à 100 000), `graine`.
    Étapes : axes et p c ; trajectoire ; entonnoir ; carte."""
    _exiger(d, "probabilite", "cout", "n")
    p, c, n = d["probabilite"], d["cout"], d["n"]
    if not (isinstance(p, (int, float)) and 0 < p < 100):
        raise PageInvalide("vecto grands_nombres : probabilite en %, strictement entre 0 et 100")
    if not (isinstance(c, (int, float)) and 0 < c <= 10_000_000):
        raise PageInvalide("vecto grands_nombres : cout positif (au plus 10 000 000)")
    if n not in (100, 1_000, 10_000, 100_000):
        raise PageInvalide("vecto grands_nombres : n = 100, 1 000, 10 000 ou 100 000")
    return 4


def charge_totale(d: dict) -> int:
    """Charge totale d'un Poisson composé : `frequence` (moyenne de Poisson, 1 à 200), sévérité `exponentielle`
    (moyenne) ou `valeurs` et `probabilites` (somme 1), `seuil`, `simulations` (500 à 8 000), `graine`.
    Étapes : histogramme simulé ; espérance et écart-type ; courbe normale ; aire au-delà du seuil et carte."""
    _exiger(d, "frequence", "seuil")
    lam = d["frequence"]
    if not (isinstance(lam, (int, float)) and 1 <= lam <= 200):
        raise PageInvalide("vecto charge_totale : frequence (moyenne de Poisson) de 1 à 200")
    if "exponentielle" in d:
        if not (isinstance(d["exponentielle"], (int, float)) and 0 < d["exponentielle"] <= 10_000_000):
            raise PageInvalide("vecto charge_totale : exponentielle = moyenne positive (au plus 10 000 000)")
    else:
        v, p = d.get("valeurs"), d.get("probabilites")
        if not (isinstance(v, list) and isinstance(p, list) and len(v) == len(p) >= 1
                and all(isinstance(x, (int, float)) and x > 0 for x in v)
                and all(isinstance(x, (int, float)) and x > 0 for x in p) and abs(sum(p) - 1) < 1e-9):
            raise PageInvalide("vecto charge_totale : `exponentielle`, ou `valeurs` positives et `probabilites` de somme 1")
    if not 500 <= d.get("simulations", 4000) <= 8000:
        raise PageInvalide("vecto charge_totale : simulations de 500 à 8 000")
    if not (isinstance(d["seuil"], (int, float)) and d["seuil"] > 0):
        raise PageInvalide("vecto charge_totale : seuil positif")
    return 4


def ajustement_moments(d: dict) -> int:
    """Méthode des moments sur un échantillon : `valeurs` (5 à 80 montants positifs), `classe` (largeur des classes
    de l'histogramme), `xmax`. Étapes : données et moments ; exponentielle de même moyenne ; loi gamma ; carte."""
    _exiger(d, "valeurs")
    v = d["valeurs"]
    if not (isinstance(v, list) and 5 <= len(v) <= 80 and all(isinstance(x, (int, float)) and x > 0 for x in v)):
        raise PageInvalide("vecto ajustement_moments : valeurs, 5 à 80 montants positifs")
    if len(set(v)) < 2:
        raise PageInvalide("vecto ajustement_moments : valeurs pas toutes égales (variance nulle)")
    c = d.get("classe")
    if c is not None and not (isinstance(c, (int, float)) and c > 0):
        raise PageInvalide("vecto ajustement_moments : classe positive")
    xm = d.get("xmax")
    if xm is not None and not (isinstance(xm, (int, float)) and xm > max(v)):
        raise PageInvalide("vecto ajustement_moments : xmax au-delà du plus grand montant")
    return 4


def vraisemblance(d: dict) -> int:
    """Log-vraisemblance d'une exponentielle : `valeurs` (3 à 200 montants positifs), `theta_min`, `theta_max`
    (encadrent la moyenne), `comparer` (facultatif, entier 2 à 20). Étapes : courbe ; pentes ; sommet et carte ;
    courbe d'un échantillon plus grand (avec `comparer`)."""
    _exiger(d, "valeurs")
    v = d["valeurs"]
    if not (isinstance(v, list) and 3 <= len(v) <= 200 and all(isinstance(x, (int, float)) and x > 0 for x in v)):
        raise PageInvalide("vecto vraisemblance : valeurs, 3 à 200 montants positifs")
    m = sum(v) / len(v)
    a, b = d.get("theta_min", 0.35 * m), d.get("theta_max", 3.2 * m)
    if not (isinstance(a, (int, float)) and isinstance(b, (int, float)) and 0 < a < m < b):
        raise PageInvalide("vecto vraisemblance : 0 < theta_min < moyenne < theta_max")
    k = d.get("comparer")
    if k is not None and not (isinstance(k, int) and 2 <= k <= 20):
        raise PageInvalide("vecto vraisemblance : comparer, entier de 2 à 20")
    return 4 if k else 3


def franchise_plafond(d: dict) -> int:
    """Franchise et plafond comme aires sous la courbe de survie d'une exponentielle : `moyenne`, `franchise`,
    `plafond` (facultatif, au-delà de la franchise), `frequence` (facultatif, nombre moyen de sinistres), `xmax`.
    Étapes : survie et aire E[X] ; franchise (assuré, assureur) ; plafond (si donné) ; carte LER et prime pure."""
    _exiger(d, "moyenne", "franchise")
    th, fr = d["moyenne"], d["franchise"]
    if not (isinstance(th, (int, float)) and 0 < th <= 10_000_000):
        raise PageInvalide("vecto franchise_plafond : moyenne positive (au plus 10 000 000)")
    xm = d.get("xmax", None)
    if not (isinstance(fr, (int, float)) and 0 < fr < (xm or 4 * th)):
        raise PageInvalide("vecto franchise_plafond : franchise positive, à gauche de xmax")
    u = d.get("plafond")
    if u is not None:
        if not (isinstance(u, (int, float)) and u > fr):
            raise PageInvalide("vecto franchise_plafond : plafond supérieur à la franchise")
        if xm is not None and u >= xm:
            raise PageInvalide("vecto franchise_plafond : plafond à gauche de xmax")
    q = d.get("frequence")
    if q is not None and not (isinstance(q, (int, float)) and 0 < q <= 1000):
        raise PageInvalide("vecto franchise_plafond : frequence (nombre moyen de sinistres) positive")
    return 4 if u is not None else 3


ANIMATIONS = {f.__name__: f for f in (axe_tronque, double_echelle, surface, puissances_10, somme, ecarts_moyenne,
                                      fraction_grille, histogramme, portefeuille, croissance, actualisation,
                                      fractionnement, perpetuite, amortissement, prix_rendement, arbre_bayes,
                                      binomiale_poisson, densite_survie, quantiles_rangs, quantile_cumule,
                                      dispersion, boite_moustaches, mediane_moyenne, grands_nombres, charge_totale,
                                      franchise_plafond, ajustement_moments, vraisemblance)}


# ---------------------------------------------------------------- valeurs atypiques et comparaison de groupes (vidéo 10)
def masquage(d: dict) -> int:
    """Une valeur s'éloigne de `depart` à `arrivee` : la moyenne et le repère « moyenne + 3 écarts-types » (division par
    n) la suivent, les limites à 1,5 écart interquartile ne bougent pas. `valeurs` : les autres valeurs (3 à 14).
    Étapes : axe et points ; repère du score z ; la valeur s'éloigne ; plafond du score z (racine de n − 1)."""
    _exiger(d, "valeurs", "depart", "arrivee", "axe")
    _axe(d["axe"], "des valeurs")
    v = list(d["valeurs"])
    if not 3 <= len(v) <= 14 or not max(v) <= d["depart"] < d["arrivee"]:
        raise PageInvalide("vecto masquage : 3 à 14 valeurs, toutes au plus égales au départ, et départ avant arrivée")
    if not all(d["axe"]["min"] <= x <= d["axe"]["max"] for x in v + [d["arrivee"]]):
        raise PageInvalide("vecto masquage : toutes les valeurs tiennent sur l'axe")
    q = [[quantile(v + [x], p) for p in (0.25, 0.75)] for x in (d["depart"], d["arrivee"])]
    if q[0] != q[1]:
        raise PageInvalide("vecto masquage : les quartiles ne doivent pas changer quand la valeur s'éloigne")
    return 4


def correction_valeur(d: dict) -> int:
    """Une valeur fausse (`fausse`) est remplacée par la bonne (`juste`) : la barre de la moyenne suit, celle de la
    médiane à peine ou pas. Étapes : axe et points ; moyenne et médiane ; la valeur est corrigée ; bilan."""
    _exiger(d, "valeurs", "fausse", "juste", "axe")
    _axe(d["axe"], "des valeurs")
    v = list(d["valeurs"]) + [d["fausse"], d["juste"]]
    if not 3 <= len(d["valeurs"]) <= 14 or d["fausse"] == d["juste"]:
        raise PageInvalide("vecto correction_valeur : 3 à 14 autres valeurs, et une valeur juste différente de la fausse")
    if d["axe"]["min"] != 0 or not all(0 <= x <= d["axe"]["max"] for x in v):
        raise PageInvalide("vecto correction_valeur : axe qui part de zéro et contient toutes les valeurs")
    return 4


def boites_groupes(d: dict) -> int:
    """Deux à quatre boîtes à moustaches sur le même axe, avec un losange blanc à la moyenne si `moyennes`.
    Étapes : une par groupe ; [moyennes] ; médianes et écarts interquartiles comparés dans une colonne à droite."""
    _exiger(d, "series", "axe")
    _axe(d["axe"], "des valeurs")
    if not 2 <= len(d["series"]) <= 4:
        raise PageInvalide("vecto boites_groupes : deux à quatre séries")
    for s in d["series"]:
        _exiger(s, "nom", "valeurs")
        if not 4 <= len(s["valeurs"]) <= 20 or not all(d["axe"]["min"] <= x <= d["axe"]["max"] for x in s["valeurs"]):
            raise PageInvalide("vecto boites_groupes : 4 à 20 valeurs par série, toutes sur l'axe")
    return len(d["series"]) + 1 + bool(d.get("moyennes"))


ANIMATIONS.update({f.__name__: f for f in (masquage, correction_valeur, boites_groupes)})

from .catalogue_liaisons import LIAISONS  # noqa: E402  (corrélation ou causalité, moindres carrés : fichier à part)

ANIMATIONS.update(LIAISONS)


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

from .catalogue_exploration import EXPLORATION  # noqa: E402  (nettoyer un tableau, comparer deux groupes : fichier à part)

ANIMATIONS.update(EXPLORATION)

from .catalogue_lois import LOIS  # noqa: E402  (lois du khi-deux, de Student et de Fisher : fichier à part)

ANIMATIONS.update(LOIS)


def moyenne_ecart(valeurs) -> tuple[float, float]:
    """Moyenne et écart-type d'une série complète (division par n), convention de la vidéo 9."""
    m = sum(valeurs) / len(valeurs)
    return m, math.sqrt(sum((v - m) ** 2 for v in valeurs) / len(valeurs))


def carres_ecarts(d: dict) -> int:
    """La variance en image : chaque écart à la moyenne devient le côté d'un carré, on prend le carré moyen, et son
    côté est l'écart-type. Étapes : points et moyenne ; écarts ; carrés ; carré moyen (variance) ; côté (écart-type)."""
    _exiger(d, "valeurs")
    v = d["valeurs"]
    if not 2 <= len(v) <= 6 or len(set(v)) == 1:
        raise PageInvalide("vecto carres_ecarts : 2 à 6 valeurs, pas toutes égales")
    m = sum(v) / len(v)
    if abs(m - round(m, 2)) > 1e-9:
        raise PageInvalide("vecto carres_ecarts : moyenne à deux décimales au plus")
    return 5


def bandes_ecart_type(d: dict) -> int:
    """Une ou deux séries sur le même axe, avec la bande « moyenne plus ou moins un écart-type ». Étapes : points de
    toutes les séries ; puis une par bande."""
    _exiger(d, "series", "axe")
    _axe(d["axe"], "des valeurs")
    if not 1 <= len(d["series"]) <= 2:
        raise PageInvalide("vecto bandes_ecart_type : une ou deux séries")
    for s in d["series"]:
        _exiger(s, "nom", "valeurs")
        m, e = moyenne_ecart(s["valeurs"])
        if not all(d["axe"]["min"] <= x <= d["axe"]["max"] for x in [*s["valeurs"], m - e, m + e]):
            raise PageInvalide("vecto bandes_ecart_type : valeurs et bandes sur l'axe")
    return 1 + len(d["series"])


def changement_unite(d: dict) -> int:
    """Effet de x + b et de a·x sur la moyenne et l'écart-type. Étapes : série de départ ; série décalée de `plus`
    (même écart-type) ; série multipliée par `fois` (écart-type multiplié)."""
    _exiger(d, "valeurs", "plus", "fois", "axe")
    _axe(d["axe"], "des valeurs")
    if d["plus"] <= 0 or d["fois"] <= 0 or not 2 <= len(d["valeurs"]) <= 10:
        raise PageInvalide("vecto changement_unite : 2 à 10 valeurs, `plus` et `fois` positifs")
    for x in d["valeurs"]:
        if not all(d["axe"]["min"] <= y <= d["axe"]["max"] for y in (x, x + d["plus"], d["fois"] * x)):
            raise PageInvalide("vecto changement_unite : valeurs transformées hors de l'axe")
    return 3


def echantillons_n1(d: dict) -> int:
    """Pourquoi n − 1 : tous les échantillons de deux valeurs (avec remise) d'une petite population ; la moyenne des
    variances divisées par n est trop petite, celle divisée par n − 1 redonne la variance de la population.
    Étapes : population ; échantillons ; division par n ; division par n − 1."""
    _exiger(d, "population")
    if len(d["population"]) != 3 or len(set(d["population"])) != 3:
        raise PageInvalide("vecto echantillons_n1 : population de 3 valeurs différentes")
    return 4


def score_z(d: dict) -> int:
    """Une ou deux valeurs lues sur l'axe de leur série (gradué en moyenne + k écarts-types), puis sur l'échelle des
    scores z. `series` : [{nom, moyenne, ecart, valeur, etiquette}] ; `gagnant` : indice mis en avant.
    Étapes : une par axe, puis une par score z."""
    _exiger(d, "series")
    if not 1 <= len(d["series"]) <= 2:
        raise PageInvalide("vecto score_z : une ou deux séries")
    for s in d["series"]:
        _exiger(s, "nom", "moyenne", "ecart", "valeur", "etiquette")
        if s["ecart"] <= 0 or abs(s["valeur"] - s["moyenne"]) > 3 * s["ecart"]:
            raise PageInvalide("vecto score_z : écart-type positif, valeur à moins de 3 écarts-types de la moyenne")
    return 2 * len(d["series"])


ANIMATIONS.update({f.__name__: f for f in (carres_ecarts, bandes_ecart_type, changement_unite, echantillons_n1,
                                           score_z)})


def _groupes(panneau: dict, nom: str):
    """Effectif de chaque groupe (entier positif) et taux entre 0 et 1, calculé sur les effectifs."""
    _exiger(panneau, "effectifs", "favorables")
    n, f = panneau["effectifs"], panneau["favorables"]
    if len(n) != len(f) or len(n) != 2 or not all(isinstance(v, int) for v in [*n, *f]) \
            or not all(0 <= b <= a and a > 0 for a, b in zip(n, f)):
        raise PageInvalide(f"vecto {nom} : deux groupes, effectifs entiers, favorables entre 0 et l'effectif")


def mosaique(d: dict) -> int:
    """Taux de deux groupes en mosaïque : largeur = part du groupe, hauteur = taux, donc aire = part × taux ; l'aire
    totale est ensuite mise à niveau, sa hauteur est le taux total (moyenne pondérée). Un ou deux `panneaux`
    [{nom, effectifs, favorables}]. Étapes : largeurs ; taux ; mise à niveau."""
    _exiger(d, "groupes", "panneaux")
    if len(d["groupes"]) != 2 or len(d["panneaux"]) not in (1, 2):
        raise PageInvalide("vecto mosaique : deux groupes, un ou deux panneaux")
    for p in d["panneaux"]:
        _exiger(p, "nom")
        _groupes(p, "mosaique")
    return 3


def simpson_droites(d: dict) -> int:
    """Taux total de deux séries selon la part du second groupe : deux segments (moyennes pondérées), un point par
    série à sa vraie répartition (inversion), puis les deux points glissent à la même répartition `part_commune`.
    Étapes : axes et segments ; points réels ; même répartition."""
    _exiger(d, "groupes", "series", "part_commune", "axe")
    if len(d["groupes"]) != 2 or len(d["series"]) != 2:
        raise PageInvalide("vecto simpson_droites : deux groupes et deux séries")
    for s in d["series"]:
        _exiger(s, "nom")
        _groupes(s, "simpson_droites")
        if not all(d["axe"]["min"] <= 100 * f / n <= d["axe"]["max"] for n, f in zip(s["effectifs"], s["favorables"])):
            raise PageInvalide("vecto simpson_droites : taux hors de l'axe")
    _axe(d["axe"], "des taux")
    if not 0 < d["part_commune"] < 1:
        raise PageInvalide("vecto simpson_droites : part_commune strictement entre 0 et 1")
    return 3


ANIMATIONS.update({f.__name__: f for f in (mosaique, simpson_droites)})


# ---------------------------------------------------------------- outils de calcul 2 (vidéo 12 du Parcours statistique)
def _dans(ax: dict, *valeurs) -> bool:
    return all(ax["min"] - 1e-9 <= v <= ax["max"] + 1e-9 for v in valeurs)


def droite_repere(d: dict) -> int:
    """Deux points placés par leurs coordonnées, la droite qui les joint, sa pente en triangle, son ordonnée à
    l'origine et son équation. Étapes : repère et point A ; point B et droite ; pente ; ordonnée à l'origine."""
    _exiger(d, "x", "y", "points")
    _axe(d["x"], "x")
    _axe(d["y"], "y")
    if len(d["points"]) != 2 or any(len(p) != 2 for p in d["points"]):
        raise PageInvalide("vecto droite_repere : deux points [x, y]")
    (xa, ya), (xb, yb) = d["points"]
    if xa >= xb or ya == yb:
        raise PageInvalide("vecto droite_repere : A à gauche de B, à deux hauteurs différentes")
    b = ya - (yb - ya) / (xb - xa) * xa
    if not _dans(d["x"], 0, xa, xb) or not _dans(d["y"], ya, yb, b):
        raise PageInvalide("vecto droite_repere : points ou ordonnée à l'origine hors du repère")
    return 4


def droites_pentes(d: dict) -> int:
    """Une droite pivote autour de son ordonnée à l'origine : pente positive, nulle, négative. Une étape par pente."""
    _exiger(d, "x", "y", "b", "pentes")
    _axe(d["x"], "x")
    _axe(d["y"], "y")
    if not 2 <= len(d["pentes"]) <= 3 or not _dans(d["x"], 0, 1) or not _dans(d["y"], d["b"], *[d["b"] + a for a in d["pentes"]]):
        raise PageInvalide("vecto droites_pentes : 2 ou 3 pentes, le pas de 1 visible dans le repère")
    return len(d["pentes"])


def croissances_comparees(d: dict) -> int:
    """Ajouter toujours autant (droite) ou multiplier toujours par autant (suite géométrique) : points et tableau.
    Étapes : suite « + r » ; suite « × q » ; premier rang où la seconde dépasse la première."""
    _exiger(d, "lineaire", "geometrique", "n", "y")
    _exiger(d["lineaire"], "u0", "r", "nom")
    _exiger(d["geometrique"], "u0", "q", "nom")
    _axe(d["y"], "y")
    n = d["n"]
    if not isinstance(n, int) or not 2 <= n <= 10:
        raise PageInvalide("vecto croissances_comparees : n entier de 2 à 10")
    vl = [d["lineaire"]["u0"] + d["lineaire"]["r"] * k for k in range(n + 1)]
    vg = [d["geometrique"]["u0"] * d["geometrique"]["q"] ** k for k in range(n + 1)]
    if not _dans(d["y"], *vl, *vg):
        raise PageInvalide("vecto croissances_comparees : valeurs hors de l'axe")
    if vg[0] >= vl[0] or not any(g > a for a, g in zip(vl, vg)):
        raise PageInvalide("vecto croissances_comparees : la suite géométrique part en dessous et dépasse l'autre avant n")
    return 3


def somme_geometrique(d: dict) -> int:
    """Démonstration de 1 + q + … + qⁿ : on multiplie par q, on soustrait, tout s'annule sauf les deux bouts.
    Étapes : S ; q fois S ; soustraction ; résultat et formule générale."""
    _exiger(d, "q", "n")
    if not (isinstance(d["q"], int) and isinstance(d["n"], int) and 2 <= d["q"] <= 5 and 2 <= d["n"] <= 6):
        raise PageInvalide("vecto somme_geometrique : q entier de 2 à 5, n entier de 2 à 6")
    return 4


def factorielle(d: dict) -> int:
    """Arbre de tous les ordres de trois objets. Étapes : premier, deuxième, troisième choix ; 3! = 6."""
    _exiger(d, "objets")
    if len(d["objets"]) != 3 or len(set(d["objets"])) != 3 or any(len(str(x)) != 1 for x in d["objets"]):
        raise PageInvalide("vecto factorielle : trois lettres différentes")
    return 4


def nombre_e(d: dict) -> int:
    """(1 + 1/n)ⁿ en barres, de n = 1 à n grand, et la limite e. `parts` commence par 1, 2.
    Étapes : n = 1 ; n = 2 ; les autres ; e."""
    _exiger(d, "parts")
    p = d["parts"]
    if p[:2] != [1, 2] or not 3 <= len(p) <= 6 or any(b <= a for a, b in zip(p, p[1:])):
        raise PageInvalide("vecto nombre_e : 3 à 6 entiers croissants, commençant par 1 et 2")
    return 4


def exp_ln(d: dict) -> int:
    """Courbe de l'exponentielle et son reflet, le logarithme népérien. Étapes : exponentielle ; reflet ; points
    qui se correspondent ; équivalence."""
    return 4


def echelle_log(d: dict) -> int:
    """Une suite géométrique sur une échelle ordinaire, puis sur une échelle logarithmique où elle devient une droite.
    Étapes : échelle ordinaire ; petites valeurs écrasées ; passage à l'échelle logarithmique ; pente."""
    _exiger(d, "u0", "q", "n", "y", "decades")
    _axe(d["y"], "y")
    dernier = d["u0"] * d["q"] ** d["n"]
    if d["u0"] < 1 or d["q"] <= 1 or not 4 <= d["n"] <= 8 or not _dans(d["y"], 0, dernier) or dernier > 10 ** d["decades"]:
        raise PageInvalide("vecto echelle_log : u0 ≥ 1, q > 1, n de 4 à 8, valeurs dans les deux échelles")
    return 4


ANIMATIONS.update({f.__name__: f for f in (droite_repere, droites_pentes, croissances_comparees, somme_geometrique,
                                           factorielle, nombre_e, exp_ln, echelle_log)})

from .catalogue_temps import TEMPS  # noqa: E402  (évolutions, indices, moyennes mobiles : fichier à part)

ANIMATIONS.update(TEMPS)

from .catalogue_echantillonnage import ECHANTILLONNAGE  # noqa: E402  (distribution d'échantillonnage : fichier à part)

ANIMATIONS.update(ECHANTILLONNAGE)


# ---------------------------------------------------------------- Parcours mathématiques 1 (second degré)
def _trinome(d: dict, *cles) -> None:
    _exiger(d, "x", "y", *cles)
    _axe(d["x"], "x")
    _axe(d["y"], "y")
    if d["a"] == 0:
        raise PageInvalide("vecto parabole : a différent de 0")


def carre_complete(d: dict) -> int:
    """x² + p x = k, résolu en complétant le carré avec des aires. `p` pair positif, `k` tel que k + (p/2)² est un
    carré parfait. Étapes : carré x² et rectangle p x ; rectangle coupé en deux ; coin manquant ; équation."""
    _exiger(d, "p", "k")
    p, k = d["p"], d["k"]
    if not (isinstance(p, int) and p > 0 and p % 2 == 0 and isinstance(k, int)):
        raise PageInvalide("vecto carre_complete : p entier pair positif, k entier")
    s = k + (p // 2) ** 2
    if s <= 0 or math.isqrt(s) ** 2 != s:
        raise PageInvalide("vecto carre_complete : k + (p/2)² doit être un carré parfait non nul")
    return 4


def paraboles_discriminant(d: dict) -> int:
    """La parabole y = a x² + b x + c glisse verticalement (trois valeurs de `c`) : discriminant positif, nul, puis
    négatif, donc deux, une, zéro solution. Étapes : une par valeur de c."""
    _trinome(d, "a", "b", "c")
    deltas = [d["b"] ** 2 - 4 * d["a"] * c for c in d["c"]]
    if len(deltas) != 3 or not (deltas[0] > 0 and deltas[1] == 0 and deltas[2] < 0):
        raise PageInvalide("vecto paraboles_discriminant : trois valeurs de c, discriminants positif, nul, négatif")
    return 3


def parabole_signe(d: dict) -> int:
    """Lire une inéquation sur la parabole y = a x² + b x + c : `sens` « >= » ou « <= » par rapport à `seuil` (0 par
    défaut). Étapes : repère et courbe ; droite du seuil et points d'intersection ; partie de la courbe qui convient,
    projetée sur l'axe ; carte de l'ensemble des solutions."""
    _trinome(d, "a", "b", "c", "sens")
    if d["sens"] not in (">=", "<="):
        raise PageInvalide("vecto parabole_signe : sens « >= » ou « <= »")
    s = d.get("seuil", 0)
    delta = d["b"] ** 2 - 4 * d["a"] * (d["c"] - s)
    if delta <= 0:
        raise PageInvalide("vecto parabole_signe : la courbe doit couper deux fois la droite du seuil")
    r = [(-d["b"] + e * math.sqrt(delta)) / (2 * d["a"]) for e in (-1, 1)]
    if not all(d["x"]["min"] < v < d["x"]["max"] for v in r) or not d["y"]["min"] <= s <= d["y"]["max"]:
        raise PageInvalide("vecto parabole_signe : points d'intersection hors du repère")
    return 4


ANIMATIONS.update({f.__name__: f for f in (carre_complete, paraboles_discriminant, parabole_signe)})

from .catalogue_sondages import SONDAGES  # noqa: E402  (erreur standard et marge d'erreur : fichier à part)

ANIMATIONS.update(SONDAGES)

from .catalogue_derivees import DERIVEES  # noqa: E402  (dérivée, Parcours mathématiques 5 : fichier à part)

ANIMATIONS.update(DERIVEES)

from .catalogue_sondage import SONDAGE  # noqa: E402  (plans de sondage : fichier à part)

ANIMATIONS.update(SONDAGE)

from .catalogue_integrales import INTEGRALES  # noqa: E402  (Parcours mathématiques 7 : fichier à part)

ANIMATIONS.update(INTEGRALES)

from .catalogue_analyse import ANALYSE  # noqa: E402  (Taylor, intégrales, changements de variables : fichier à part)

ANIMATIONS.update(ANALYSE)

from .catalogue_non_reponse import NON_REPONSE  # noqa: E402  (non-réponse, calage, grappes, poids de réplication : fichier à part)

ANIMATIONS.update(NON_REPONSE)

from .catalogue_adequation import ADEQUATION  # noqa: E402  (tests d'adéquation : fichier à part)

ANIMATIONS.update(ADEQUATION)

from .catalogue_mortalite import MORTALITE  # noqa: E402  (mortalité : fichier à part)

ANIMATIONS.update(MORTALITE)

from .catalogue_assurances import ASSURANCES  # noqa: E402  (assurances vie : fichier à part)

ANIMATIONS.update(ASSURANCES)

from .catalogue_lois_jointes import LOIS_JOINTES  # noqa: E402  (loi jointe, DEC-133 et DEC-134 : fichier à part)

ANIMATIONS.update(LOIS_JOINTES)

# Parcours probabilités, vidéo 1
ANIMATIONS.update({f.__name__: f for f in (evenements, deux_des, frequence)})
