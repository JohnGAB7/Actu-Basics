"""Animations vectorielles disponibles : contrôle des données de la fiche et nombre d'étapes (côté moteur, sans
Manim). Le dessin lui-même est dans animations.py (côté Manim). Chaque fonction lève PageInvalide si les données
sont incohérentes et renvoie le nombre d'étapes, c'est-à-dire d'instants à caler sur la voix."""
from __future__ import annotations

import math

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


# ---------------------------------------------------------------- dénombrement (Parcours probabilités, vidéo 2)
def arbre_choix(d: dict) -> int:
    """Arbre des choix successifs (principe multiplicatif) : un niveau de branches par étape de choix, avec le
    produit partiel ; puis le total des chemins. `niveaux` : 2 ou 3 listes {nom, options}, 2 à 4 options chacune,
    au plus 24 chemins. Étapes : un niveau chacun ; total."""
    _exiger(d, "niveaux")
    nv = d["niveaux"]
    if not isinstance(nv, list) or not 2 <= len(nv) <= 3:
        raise PageInvalide("vecto arbre_choix : 2 ou 3 niveaux")
    total = 1
    for n in nv:
        if not isinstance(n, dict) or "options" not in n or not 2 <= len(n["options"]) <= 4:
            raise PageInvalide("vecto arbre_choix : chaque niveau a 2 à 4 options")
        total *= len(n["options"])
    if total > 24:
        raise PageInvalide("vecto arbre_choix : au plus 24 chemins")
    return len(nv) + 1


def cases_choix(d: dict) -> int:
    """k cases remplies l'une après l'autre parmi n objets distincts, sans remise : n × (n−1) × … choix, produit =
    arrangements A(n, k) ; avec `combinaisons: true`, les k! ordres d'un même groupe, puis C(n, k) = A(n, k) / k!.
    Étapes : objets et cases ; remplissage ; produit (; ordres d'un groupe ; division)."""
    _exiger(d, "n", "k")
    n, k = d["n"], d["k"]
    if not isinstance(n, int) or not isinstance(k, int) or not 2 <= k <= 4 or not k < n <= 12:
        raise PageInvalide("vecto cases_choix : entiers 2 ≤ k ≤ 4 et k < n ≤ 12")
    obj = d.get("objets")
    if obj is not None and (len(obj) != n or len(set(map(str, obj))) != n):
        raise PageInvalide("vecto cases_choix : `objets` = n libellés différents")
    if d.get("combinaisons") and (obj is None or k > 3):
        raise PageInvalide("vecto cases_choix : `combinaisons` demande `objets` et k ≤ 3 (k! ordres affichés)")
    if d.get("cases") is not None and len(d["cases"]) != k:
        raise PageInvalide("vecto cases_choix : `cases` = k libellés")
    return 5 if d.get("combinaisons") else 3


# ---------------------------------------------------------------- formule de l'union, anniversaires (vidéo 3)
def venn(d: dict) -> int:
    """Deux événements A et B dans l'univers (deux disques qui se chevauchent) : A, puis B, puis l'intersection
    comptée deux fois, puis la réunion et la formule P(A ∪ B) = P(A) + P(B) − P(A ∩ B), calculée par le moteur.
    `A`, `B`, `inter` : nombres (probabilités ou effectifs, `prefixe` « P » ou « card »). Étapes : 4."""
    _exiger(d, "A", "B", "inter")
    a, b, c = d["A"], d["B"], d["inter"]
    if not all(isinstance(x, (int, float)) and x >= 0 for x in (a, b, c)) or c > min(a, b):
        raise PageInvalide("vecto venn : A, B, inter positifs et inter ≤ min(A, B)")
    if d.get("prefixe", "P") not in ("P", "card"):
        raise PageInvalide("vecto venn : prefixe « P » ou « card »")
    if d.get("prefixe", "P") == "P" and a + b - c > 1 + 1e-9:
        raise PageInvalide("vecto venn : P(A ∪ B) dépasse 1")
    return 4


def anniversaires(d: dict) -> int:
    """Probabilité qu'au moins deux personnes parmi n partagent leur anniversaire (365 jours équiprobables),
    courbe de n = 1 à `n_max`, droite 1/2, puis une étape par valeur de `marques` (point et valeur calculée).
    Étapes : axes et droite ; courbe ; une par marque."""
    _exiger(d, "n_max", "marques")
    if not isinstance(d["n_max"], int) or not 20 <= d["n_max"] <= 100:
        raise PageInvalide("vecto anniversaires : n_max entier de 20 à 100")
    m = d["marques"]
    if not 1 <= len(m) <= 3 or any(not isinstance(x, int) or not 2 <= x <= d["n_max"] for x in m):
        raise PageInvalide("vecto anniversaires : 1 à 3 marques entières entre 2 et n_max")
    return 2 + len(m)


# ---------------------------------------------------------------- probabilité conditionnelle (vidéo 4)
def tableau_croise(d: dict) -> int:
    """Tableau croisé 2 × 2 d'effectifs avec totaux calculés, puis restriction de l'univers à une ligne (la
    condition), la case visée et P(colonne | ligne) = case / total de la ligne ; avec `comparer: true`, P(colonne)
    sur tout l'univers et le verdict indépendants / dépendants. Étapes : tableau ; restriction ; probabilité
    conditionnelle (; comparaison)."""
    _exiger(d, "lignes", "colonnes", "effectifs", "condition", "cible")
    e = d["effectifs"]
    if len(d["lignes"]) != 2 or len(d["colonnes"]) != 2 or len(e) != 2 or any(len(r) != 2 for r in e):
        raise PageInvalide("vecto tableau_croise : 2 lignes, 2 colonnes, effectifs 2 × 2")
    if any(not isinstance(x, int) or x < 0 for r in e for x in r) or sum(map(sum, e)) == 0:
        raise PageInvalide("vecto tableau_croise : effectifs entiers positifs")
    if d["condition"] not in (0, 1) or d["cible"] not in (0, 1) or sum(e[d["condition"]]) == 0:
        raise PageInvalide("vecto tableau_croise : condition et cible = 0 ou 1 (ligne non vide)")
    return 4 if d.get("comparer") else 3


def arbre_proba(d: dict) -> int:
    """Arbre pondéré à deux niveaux : une partition (2 à 4 groupes, probabilités de somme 1), puis pour chaque groupe
    l'événement et son contraire (probabilités conditionnelles). Étapes : groupes ; événement sachant chaque groupe ;
    produits le long des chemins ; probabilités totales (; formule de Bayes pour le groupe `cible`)."""
    _exiger(d, "groupes", "evenement", "sachant")
    g, ps = d["groupes"], d["sachant"]
    if not 2 <= len(g) <= 4 or len(ps) != len(g):
        raise PageInvalide("vecto arbre_proba : 2 à 4 groupes, une probabilité « sachant » par groupe")
    for x in g:
        if not isinstance(x, dict) or "nom" not in x or "p" not in x:
            raise PageInvalide("vecto arbre_proba : chaque groupe a un nom et une probabilité p")
    pg = [x["p"] for x in g]
    if any(not 0 < v < 1 for v in pg) or abs(sum(pg) - 1) > 1e-9:
        raise PageInvalide("vecto arbre_proba : probabilités des groupes strictement entre 0 et 1, de somme 1")
    if any(not 0 <= v <= 1 for v in ps):
        raise PageInvalide("vecto arbre_proba : probabilités « sachant » entre 0 et 1")
    if sum(a * b for a, b in zip(pg, ps)) == 0:
        raise PageInvalide("vecto arbre_proba : l'événement doit avoir une probabilité non nulle")
    c = d.get("cible")
    if c is not None and c not in range(len(g)):
        raise PageInvalide("vecto arbre_proba : cible = indice d'un groupe")
    return 4 if c is None else 5


def _proba_valeur(v) -> float:
    """Probabilité donnée en nombre ou en fraction « a/b »."""
    if isinstance(v, str) and "/" in v:
        a, b = v.split("/", 1)
        return int(a) / int(b)
    return float(v)


def loi_discrete(d: dict) -> int:
    """Loi d'une variable aléatoire discrète : tableau des valeurs et probabilités (nombres ou fractions « a/b »,
    somme 1), diagramme en bâtons, produits x × P(X = x) et espérance, puis point d'équilibre E(X) sous le
    diagramme. Étapes : tableau ; bâtons ; espérance ; équilibre."""
    _exiger(d, "valeurs", "probas")
    x, p = d["valeurs"], d["probas"]
    if not 2 <= len(x) <= 7 or len(p) != len(x) or sorted(x) != list(x) or len(set(x)) != len(x):
        raise PageInvalide("vecto loi_discrete : 2 à 7 valeurs croissantes distinctes, une probabilité chacune")
    try:
        q = [_proba_valeur(v) for v in p]
    except (ValueError, ZeroDivisionError):
        raise PageInvalide("vecto loi_discrete : probabilité illisible (nombre ou « a/b »)") from None
    if any(not 0 <= v <= 1 for v in q) or abs(sum(q) - 1) > 1e-9:
        raise PageInvalide("vecto loi_discrete : probabilités entre 0 et 1, de somme 1")
    return 4


def binomiale_arbre(d: dict) -> int:
    """Schéma de Bernoulli en arbre : n épreuves (2 à 4) succès S / échec E de probabilité p (nombre ou « a/b »),
    chemins à k succès surlignés et comptés, probabilité d'un chemin, puis P(X = k) = C(n, k) p^k (1 - p)^(n - k).
    Étapes : arbre ; chemins à k succès ; probabilité d'un chemin ; formule."""
    _exiger(d, "n", "p", "k")
    n, k = d["n"], d["k"]
    if not isinstance(n, int) or not 2 <= n <= 4 or not isinstance(k, int) or not 0 <= k <= n:
        raise PageInvalide("vecto binomiale_arbre : n de 2 à 4, k de 0 à n")
    try:
        p = _proba_valeur(d["p"])
    except (ValueError, ZeroDivisionError):
        raise PageInvalide("vecto binomiale_arbre : p illisible (nombre ou « a/b »)") from None
    if not 0 < p < 1:
        raise PageInvalide("vecto binomiale_arbre : p strictement entre 0 et 1")
    return 4


LOIS_COMPTAGE = ("geometrique", "poisson", "binomiale", "binomiale_negative", "hypergeometrique")


def debut_comptage(d: dict) -> int:
    """Première valeur de la loi : 1 (géométrique), r (binomiale négative, rang du r-ième succès), sinon 0."""
    return 1 if d["loi"] == "geometrique" else d["r"] if d["loi"] == "binomiale_negative" else 0


def fin_comptage(d: dict):
    """Dernière valeur possible (lois à support fini), sinon None."""
    if d["loi"] == "binomiale":
        return d["n"]
    if d["loi"] == "hypergeometrique":
        return min(d["n"], d["K"])
    return None


def _loi_comptage_ok(d: dict, quoi: str) -> None:
    loi = d.get("loi")
    if loi not in LOIS_COMPTAGE:
        raise PageInvalide(f"vecto loi_comptage : {quoi} « loi » parmi {', '.join(LOIS_COMPTAGE)}")
    if loi == "poisson":
        lam = d.get("lambda")
        if not isinstance(lam, (int, float)) or not 0 < lam <= 20:
            raise PageInvalide("vecto loi_comptage : lambda entre 0 (exclu) et 20")
    elif loi == "hypergeometrique":
        N, K, n = d.get("N"), d.get("K"), d.get("n")
        if not all(isinstance(v, int) for v in (N, K, n)) or not (1 <= K < N <= 1000 and 1 <= n <= N):
            raise PageInvalide("vecto loi_comptage : hypergéométrique, entiers N, K, n avec 1 ≤ K < N ≤ 1000, 1 ≤ n ≤ N")
    else:
        try:
            p = _proba_valeur(d.get("p"))
        except (TypeError, ValueError, ZeroDivisionError):
            raise PageInvalide("vecto loi_comptage : p illisible (nombre ou « a/b »)") from None
        if not 0 < p < 1:
            raise PageInvalide("vecto loi_comptage : p strictement entre 0 et 1")
        if loi == "binomiale" and (not isinstance(d.get("n"), int) or not 1 <= d["n"] <= 1000):
            raise PageInvalide("vecto loi_comptage : n entier de 1 à 1000 pour la binomiale")
        if loi == "binomiale_negative" and (not isinstance(d.get("r"), int) or not 1 <= d["r"] <= 50):
            raise PageInvalide("vecto loi_comptage : r entier de 1 à 50 pour la binomiale négative")


def loi_comptage(d: dict) -> int:
    """Loi de comptage (géométrique sur 1, 2, 3…, binomiale négative « r », « p » sur r, r + 1… (rang du r-ième succès),
    Poisson, binomiale ou hypergéométrique « N », « K », « n » sur 0, 1, 2…) en diagramme en bâtons
    calculé par la machine, jusqu'à la valeur « jusqu_a » (au plus 12 bâtons) ; « evenement » {max: m} (X ≤ m),
    {min: m} (X ≥ m, par le contraire) ou {egal: m} surligne les bâtons et additionne ; puis l'espérance ; et,
    avec « comparer » (une autre loi de comptage), les bâtons de la seconde loi à côté, pour les comparer.
    Étapes : bâtons ; événement ; espérance ; [comparaison]."""
    _exiger(d, "loi", "jusqu_a", "evenement")
    _loi_comptage_ok(d, "")
    debut = debut_comptage(d)
    k = d["jusqu_a"]
    if not isinstance(k, int) or not debut + 2 <= k <= debut + 11:
        raise PageInvalide("vecto loi_comptage : « jusqu_a » donne 3 à 12 bâtons")
    if fin_comptage(d) is not None and k > fin_comptage(d):
        raise PageInvalide("vecto loi_comptage : « jusqu_a » au plus la plus grande valeur possible de la loi")
    ev = d["evenement"]
    if not isinstance(ev, dict) or len(ev) != 1 or next(iter(ev)) not in ("max", "min", "egal"):
        raise PageInvalide("vecto loi_comptage : « evenement » {max: m}, {min: m} ou {egal: m}")
    m = next(iter(ev.values()))
    if not isinstance(m, int) or not debut <= m <= k:
        raise PageInvalide("vecto loi_comptage : la valeur de l'événement doit être un bâton affiché")
    if "comparer" in d:
        c = d["comparer"]
        if (not isinstance(c, dict) or {c.get("loi"), d["loi"]} & {"geometrique", "binomiale_negative"}
                or c.get("loi") == d["loi"]):
            raise PageInvalide("vecto loi_comptage : « comparer » se fait entre deux lois différentes parmi Poisson, "
                               "binomiale et hypergéométrique")
        _loi_comptage_ok(c, "comparer :")
        if fin_comptage(c) is not None and k > fin_comptage(c):
            raise PageInvalide("vecto loi_comptage : « jusqu_a » au plus n pour la binomiale comparée")
        return 4
    return 3


def densite_aire(d: dict) -> int:
    """Densité d'une variable continue : courbe de f (« exponentielle » de paramètre lambda, « uniforme » sur [a, b],
    « puissance » f(x) = (k + 1) x^k / m^(k + 1) sur [0, m], « normale » de paramètres mu et sigma, « lognormale »
    (ln X normale de paramètres mu et sigma) « pareto » de paramètres alpha et theta, f(x) = alpha theta^alpha /
    (x + theta)^(alpha + 1), « gamma » de paramètres alpha (1 à 10) et theta (échelle), ou « beta » de paramètres
    entiers a et b sur [0, 1]), aire totale égale à 1, aire sur l'« intervalle » [u, v] calculée par la machine (u peut
    valoir « -inf » pour la normale, v « inf » pour un support non borné), puis l'espérance (sauf « esperance:
    false »). Étapes : courbe ; aire totale ; intervalle ; [espérance]."""
    _exiger(d, "loi", "intervalle")
    loi = d["loi"]
    inf = float("inf")

    def positif(*cles, borne=1e6):
        for c in cles:
            v = d.get(c)
            if not isinstance(v, (int, float)) or isinstance(v, bool) or not 0 < v <= borne:
                raise PageInvalide(f"vecto densite_aire : « {c} » nombre strictement positif")
    if loi == "exponentielle":
        positif("lambda", borne=10)
        lo, hi = 0, inf
    elif loi == "uniforme":
        a, b = d.get("a"), d.get("b")
        if not all(isinstance(v, (int, float)) for v in (a, b)) or not a < b:
            raise PageInvalide("vecto densite_aire : uniforme sur [a, b] avec a < b")
        lo, hi = a, b
    elif loi == "puissance":
        k, m = d.get("k"), d.get("m")
        if not isinstance(k, int) or not 0 <= k <= 4 or not isinstance(m, (int, float)) or m <= 0:
            raise PageInvalide("vecto densite_aire : puissance avec k entier de 0 à 4 et m > 0")
        lo, hi = 0, m
    elif loi == "normale":
        positif("sigma")
        if not isinstance(d.get("mu"), (int, float)):
            raise PageInvalide("vecto densite_aire : « mu » nombre")
        lo, hi = -inf, inf
    elif loi == "lognormale":
        positif("sigma", borne=3)
        if not isinstance(d.get("mu"), (int, float)) or abs(d["mu"]) > 20:
            raise PageInvalide("vecto densite_aire : « mu » nombre (logarithme)")
        lo, hi = 0, inf
    elif loi == "pareto":
        positif("alpha", "theta")
        lo, hi = 0, inf
        if d.get("esperance", True) and d["alpha"] <= 1:
            raise PageInvalide("vecto densite_aire : espérance infinie si alpha au plus 1 (esperance: false)")
    elif loi == "gamma":
        al = d.get("alpha")
        if not isinstance(al, (int, float)) or isinstance(al, bool) or not 1 <= al <= 10:
            raise PageInvalide("vecto densite_aire : gamma avec « alpha » de 1 à 10")
        positif("theta")
        lo, hi = 0, inf
    elif loi == "beta":
        for c in ("a", "b"):
            v = d.get(c)
            if not isinstance(v, int) or isinstance(v, bool) or not 1 <= v <= 10:
                raise PageInvalide(f"vecto densite_aire : bêta avec « {c} » entier de 1 à 10")
        lo, hi = 0, 1
    else:
        raise PageInvalide("vecto densite_aire : « loi » parmi exponentielle, uniforme, puissance, normale, "
                           "lognormale, pareto, gamma, beta")
    iv = d["intervalle"]
    if not isinstance(iv, list) or len(iv) != 2:
        raise PageInvalide("vecto densite_aire : « intervalle » [u, v]")
    u, v = iv
    if u == "-inf":
        if loi != "normale":
            raise PageInvalide("vecto densite_aire : « -inf » seulement pour la normale")
        u = -inf
    if v == "inf":
        if hi != inf:
            raise PageInvalide("vecto densite_aire : « inf » seulement pour un support non borné")
        v = inf
    if not all(isinstance(t, (int, float)) for t in (u, v)) or not lo <= u < v <= hi or (u == -inf and v == inf):
        raise PageInvalide("vecto densite_aire : intervalle croissant, dans le support de la loi")
    if "x_max" in d and (not isinstance(d["x_max"], (int, float)) or d["x_max"] <= max(lo, u if u > -inf else lo)):
        raise PageInvalide("vecto densite_aire : « x_max » au-delà du début de l'intervalle")
    return 4 if d.get("esperance", True) else 3


def loi_jointe(d: dict) -> int:
    """Loi jointe d'un couple (X, Y) discret : tableau des probabilités P(X = x, Y = y) (2 à 4 valeurs « x » en
    lignes, 2 à 4 valeurs « y » en colonnes, « p » de somme 1), lois marginales calculées, puis E(X), E(Y), E(XY) et
    Cov(X, Y) avec le verdict d'indépendance ; avec « somme: true », la loi de S = X + Y (cases de même somme
    colorées). Étapes : tableau ; marges ; covariance (; somme)."""
    _exiger(d, "x", "y", "p")
    xs, ys, p = d["x"], d["y"], d["p"]
    nombre = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if not (isinstance(xs, list) and isinstance(ys, list) and 2 <= len(xs) <= 4 and 2 <= len(ys) <= 4
            and all(map(nombre, xs + ys)) and len(set(xs)) == len(xs) and len(set(ys)) == len(ys)):
        raise PageInvalide("vecto loi_jointe : 2 à 4 valeurs numériques distinctes pour « x » et pour « y »")
    if not (isinstance(p, list) and len(p) == len(xs) and all(isinstance(r, list) and len(r) == len(ys) for r in p)):
        raise PageInvalide("vecto loi_jointe : « p » a une ligne par valeur de x et une colonne par valeur de y")
    if any(not nombre(v) or v < 0 for r in p for v in r) or abs(sum(map(sum, p)) - 1) > 1e-9:
        raise PageInvalide("vecto loi_jointe : probabilités positives de somme 1")
    return 4 if d.get("somme") else 3


def somme_iid(d: dict) -> int:
    """Théorème central limite : loi exacte de la somme S_n de n copies indépendantes d'une variable discrète
    (« loi » : « de » pour un dé équilibré, ou {valeurs: entiers, probas: somme 1}), pour chaque n de la liste
    « n » (2 à 4 valeurs croissantes, au plus 60), puis la courbe de la loi normale N(n mu ; n sigma²) posée sur
    le dernier diagramme. Étapes : une par valeur de n ; courbe normale."""
    _exiger(d, "loi", "n")
    loi = d["loi"]
    if loi != "de":
        if not isinstance(loi, dict) or "valeurs" not in loi or "probas" not in loi:
            raise PageInvalide("vecto somme_iid : « loi » vaut « de » ou {valeurs, probas}")
        v, q = loi["valeurs"], loi["probas"]
        if (not isinstance(v, list) or not isinstance(q, list) or len(v) != len(q) or not 2 <= len(v) <= 8
                or any(not isinstance(x, int) or isinstance(x, bool) for x in v) or len(set(v)) != len(v)
                or any(not isinstance(x, (int, float)) or x < 0 for x in q) or abs(sum(q) - 1) > 1e-9):
            raise PageInvalide("vecto somme_iid : 2 à 8 valeurs entières distinctes, probabilités de somme 1")
        if max(v) - min(v) > 20:
            raise PageInvalide("vecto somme_iid : valeurs dans un intervalle de longueur au plus 20")
    n = d["n"]
    if (not isinstance(n, list) or not 2 <= len(n) <= 4 or any(not isinstance(k, int) or not 1 <= k <= 60 for k in n)
            or sorted(set(n)) != n):
        raise PageInvalide("vecto somme_iid : « n » = 2 à 4 entiers croissants de 1 à 60")
    return len(n) + 1


def esperance_totale(d: dict) -> int:
    """Loi de l'espérance totale sur un arbre : une partition (2 à 4 « groupes » {nom, p, esperance[, variance]},
    probabilités de somme 1), l'espérance conditionnelle E(X | groupe) au bout de chaque branche, les produits
    p × E(X | groupe), puis E(X) = somme des produits ; avec « variance: true » (chaque groupe a sa variance), la loi
    de la variance totale V(X) = E(V(X | G)) + V(E(X | G)). Étapes : groupes ; espérances conditionnelles ;
    produits ; total (; variance totale)."""
    _exiger(d, "groupes")
    g = d["groupes"]
    nombre = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if not isinstance(g, list) or not 2 <= len(g) <= 4:
        raise PageInvalide("vecto esperance_totale : 2 à 4 groupes")
    for x in g:
        if not isinstance(x, dict) or not all(k in x for k in ("nom", "p", "esperance")):
            raise PageInvalide("vecto esperance_totale : chaque groupe a nom, p et esperance")
        if not nombre(x["p"]) or not 0 < x["p"] <= 1 or not nombre(x["esperance"]):
            raise PageInvalide("vecto esperance_totale : p dans ]0 ; 1], esperance nombre")
        if d.get("variance") and (not nombre(x.get("variance")) or x["variance"] < 0):
            raise PageInvalide("vecto esperance_totale : « variance: true » demande une variance positive par groupe")
    if abs(sum(x["p"] for x in g) - 1) > 1e-9:
        raise PageInvalide("vecto esperance_totale : probabilités des groupes de somme 1")
    return 5 if d.get("variance") else 4


def repartition(d: dict) -> int:
    """Fonction de répartition d'une loi continue (mêmes lois et paramètres que densite_aire) : la densité en haut,
    puis l'aire cumulée qui balaie la densité pendant que la courbe de F(x) = P(X ≤ x) se trace en bas, puis le
    « quantile » d'ordre q (0 < q < 1) lu à rebours : F(x_q) = q. Étapes : densité ; répartition ; quantile."""
    _exiger(d, "loi", "quantile")
    q = d["quantile"]
    if not isinstance(q, (int, float)) or isinstance(q, bool) or not 0 < q < 1:
        raise PageInvalide("vecto repartition : « quantile » strictement entre 0 et 1")
    loi = d["loi"]
    bornes = {"uniforme": [d.get("a"), d.get("b")], "puissance": [0, d.get("m")], "normale": ["-inf", d.get("mu")]}
    d2 = {k: v for k, v in d.items() if k not in ("quantile", "x_max")}
    d2["intervalle"] = bornes.get(loi, [0, "inf"])
    d2["esperance"] = False
    densite_aire(d2)
    if "x_max" in d and (not isinstance(d["x_max"], (int, float)) or d["x_max"] <= 0):
        raise PageInvalide("vecto repartition : « x_max » positif")
    return 3


_LOIS_FGM = {"bernoulli": ("p",), "binomiale": ("n", "p"), "poisson": ("lambda",), "exponentielle": ("lambda",),
             "normale": ("mu", "sigma")}


def fgm(d: dict) -> int:
    """Fonction génératrice des moments M(t) = E(e^{tX}) d'une loi usuelle (« bernoulli » p, « binomiale » n et p,
    « poisson » lambda, « exponentielle » lambda, « normale » mu et sigma), tracée autour de t = 0 (« t_max »
    facultatif ; pour l'exponentielle, t_max < lambda) : la courbe passe par (0, 1), sa tangente en 0 a pour pente
    E(X) = M'(0), puis M''(0) = E(X²) et V(X) = M''(0) − M'(0)². Étapes : courbe ; tangente ; second moment."""
    _exiger(d, "loi")
    loi = d["loi"]
    if loi not in _LOIS_FGM:
        raise PageInvalide("vecto fgm : loi bernoulli, binomiale, poisson, exponentielle ou normale")
    _exiger(d, *_LOIS_FGM[loi])
    nombre = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    for c in _LOIS_FGM[loi]:
        if not nombre(d[c]):
            raise PageInvalide(f"vecto fgm : « {c} » doit être un nombre")
    if "p" in d and loi in ("bernoulli", "binomiale") and not 0 < d["p"] < 1:
        raise PageInvalide("vecto fgm : 0 < p < 1")
    if loi == "binomiale" and (not isinstance(d["n"], int) or not 1 <= d["n"] <= 100):
        raise PageInvalide("vecto fgm : n entier entre 1 et 100")
    if loi in ("poisson", "exponentielle") and not 0 < d["lambda"] <= 1e4:
        raise PageInvalide("vecto fgm : lambda strictement positif")
    if loi == "normale" and not d["sigma"] > 0:
        raise PageInvalide("vecto fgm : sigma strictement positif")
    if "t_max" in d:
        if not nombre(d["t_max"]) or d["t_max"] <= 0:
            raise PageInvalide("vecto fgm : t_max strictement positif")
        if loi == "exponentielle" and d["t_max"] >= d["lambda"]:
            raise PageInvalide("vecto fgm : pour l'exponentielle, t_max < lambda")
    return 3


def _dbl_integrale(termes, x_bornes, bas, haut, n=2000):
    """Intégrale de f(x, y) = somme c x^px y^py sur {x0 < x < x1, bas(x) < y < haut(x)}, bornes affines
    [pente, ordonnée] ; intégration exacte en y, Simpson en x (bornes coupées si haut < bas)."""
    x0, x1 = x_bornes
    if x1 <= x0:
        return 0.0

    def g(x):
        a, b = bas[0] * x + bas[1], haut[0] * x + haut[1]
        if b <= a:
            return 0.0
        return sum(c * x ** px * (b ** (py + 1) - a ** (py + 1)) / (py + 1) for c, px, py in termes)
    h = (x1 - x0) / n
    s = g(x0) + g(x1) + sum((4 if i % 2 else 2) * g(x0 + i * h) for i in range(1, n))
    return s * h / 3


def _affine(v, nom):
    if (not isinstance(v, list) or len(v) != 2
            or not all(isinstance(t, (int, float)) and not isinstance(t, bool) for t in v)):
        raise PageInvalide(f"vecto integrale_double : « {nom} » = [pente, ordonnée]")


def integrale_double(d: dict) -> int:
    """Densité jointe f(x, y) = somme des « termes » [c, px, py] (c x^px y^py) sur un « support » {x: [x0, x1],
    bas: [pente, ordonnée], haut: [pente, ordonnée]} (y entre deux droites ; aire sous f égale à 1, vérifiée), puis
    l'événement {bas_r(x) < y < haut_r(x)} (« region », mêmes clés, x facultatif), hachuré bande par bande, une
    bande verticale typique avec ses bornes, et la probabilité calculée par la machine (« evenement » : écriture
    LaTeX de l'événement, ex. « X+Y\\leq 1 »). Étapes : support ; région ; bande et résultat."""
    _exiger(d, "termes", "support", "region", "evenement")
    t = d["termes"]
    if (not isinstance(t, list) or not 1 <= len(t) <= 4 or not all(
            isinstance(u, list) and len(u) == 3 and isinstance(u[0], (int, float)) and not isinstance(u[0], bool)
            and all(isinstance(k, int) and 0 <= k <= 4 for k in u[1:]) for u in t)):
        raise PageInvalide("vecto integrale_double : 1 à 4 termes [c, px, py], puissances entières de 0 à 4")
    for cle in ("support", "region"):
        z = d[cle]
        if not isinstance(z, dict):
            raise PageInvalide(f"vecto integrale_double : « {cle} » est un dictionnaire")
        _exiger(z, "bas", "haut")
        _affine(z["bas"], cle + ".bas")
        _affine(z["haut"], cle + ".haut")
    sx = d["support"].get("x")
    if (not isinstance(sx, list) or len(sx) != 2 or not all(isinstance(v, (int, float)) for v in sx)
            or not sx[0] < sx[1]):
        raise PageInvalide("vecto integrale_double : support.x = [x0, x1] avec x0 < x1")
    tot = _dbl_integrale(t, sx, d["support"]["bas"], d["support"]["haut"])
    if abs(tot - 1) > 1e-3:
        raise PageInvalide(f"vecto integrale_double : l'intégrale de f sur le support vaut {tot:.4f}, pas 1")
    if not isinstance(d["evenement"], str) or not d["evenement"].strip():
        raise PageInvalide("vecto integrale_double : « evenement » (LaTeX) requis")
    return 3


def ordre(d: dict) -> int:
    """Minimum et maximum de n variables indépendantes de même loi (« uniforme » sur [a, b] ou « exponentielle » de
    paramètre lambda), 2 ≤ n ≤ 10 : la fonction de répartition F, puis celle du maximum F^n (décalée vers la droite),
    puis celle du minimum 1 − (1 − F)^n (décalée vers la gauche), avec leurs espérances. Étapes : F ; max ; min."""
    _exiger(d, "loi", "n")
    if d["loi"] not in ("uniforme", "exponentielle"):
        raise PageInvalide("vecto ordre : loi uniforme ou exponentielle")
    n = d["n"]
    if not isinstance(n, int) or isinstance(n, bool) or not 2 <= n <= 10:
        raise PageInvalide("vecto ordre : n entier entre 2 et 10")
    d2 = {k: v for k, v in d.items() if k != "n"}
    d2["intervalle"] = [d.get("a", 0), d.get("b", 1)] if d["loi"] == "uniforme" else [0, "inf"]
    d2["esperance"] = False
    densite_aire(d2)
    return 3


def paiement(d: dict) -> int:
    """Paiement de l'assureur pour une perte X (lois de densite_aire : « exponentielle », « uniforme », « pareto »…),
    avec une « franchise » d ≥ 0, un « plafond » u > d facultatif (montant de perte couvert au plus) et une
    « coassurance » c dans ]0, 1] facultative : en haut, la fonction de paiement c (min(X, u) − d)+ ; en bas, la
    fonction de survie S(x) = P(X > x) et l'aire entre d et u, qui vaut le paiement moyen par sinistre (fois c).
    Étapes : survie ; fonction de paiement ; aire et paiement moyen."""
    _exiger(d, "loi", "franchise")
    nombre = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if not nombre(d["franchise"]) or d["franchise"] < 0:
        raise PageInvalide("vecto paiement : franchise positive ou nulle")
    if "plafond" in d and (not nombre(d["plafond"]) or d["plafond"] <= d["franchise"]):
        raise PageInvalide("vecto paiement : plafond strictement supérieur à la franchise")
    if "coassurance" in d and (not nombre(d["coassurance"]) or not 0 < d["coassurance"] <= 1):
        raise PageInvalide("vecto paiement : coassurance dans ]0 ; 1]")
    d2 = {k: v for k, v in d.items() if k not in ("franchise", "plafond", "coassurance", "x_max")}
    d2["intervalle"] = [d["franchise"], d.get("plafond", "inf")]
    d2["esperance"] = False
    densite_aire(d2)
    return 3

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


def _loi_conv(z, cle):
    if not isinstance(z, dict) or z.get("loi") not in ("uniforme", "exponentielle"):
        raise PageInvalide(f"vecto convolution : « {cle} » = {{loi: uniforme, a, b}} ou {{loi: exponentielle, lambda}}")
    if z["loi"] == "uniforme":
        a, b = z.get("a"), z.get("b")
        if not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in (a, b)) or not 0 <= a < b <= 20:
            raise PageInvalide(f"vecto convolution : « {cle} » uniforme sur [a, b], 0 <= a < b <= 20")
        return a, b
    lam = z.get("lambda")
    if not isinstance(lam, (int, float)) or isinstance(lam, bool) or not 0.05 <= lam <= 10:
        raise PageInvalide(f"vecto convolution : « {cle} » exponentielle avec lambda de 0,05 à 10")
    return 0, 4.5 / lam


def convolution(d: dict) -> int:
    """Densité de S = X + Y (X et Y indépendantes, « x » et « y » : {loi: uniforme, a, b} ou {loi: exponentielle,
    lambda}) par la convolution f_S(s) = intégrale de f_X(x) f_Y(s - x) dx : les deux densités ; la densité de Y
    retournée et décalée en « s » (1 à 3 valeurs, la première détaillée), l'aire du produit dorée et le point
    (s, f_S(s)) ; balayage de s qui trace f_S ; [« formule » : écriture LaTeX du résultat]. Étapes : densités ;
    retournement en s ; balayage ; [formule]."""
    _exiger(d, "x", "y", "s")
    ax, bx = _loi_conv(d["x"], "x")
    ay, by = _loi_conv(d["y"], "y")
    s = d["s"]
    if (not isinstance(s, list) or not 1 <= len(s) <= 3
            or not all(isinstance(v, (int, float)) and not isinstance(v, bool) and ax + ay < v < bx + by for v in s)):
        raise PageInvalide("vecto convolution : « s » liste de 1 à 3 valeurs dans le support de X + Y")
    if "formule" in d and (not isinstance(d["formule"], str) or not d["formule"].strip()):
        raise PageInvalide("vecto convolution : « formule » LaTeX non vide")
    return 4 if "formule" in d else 3


def _nb(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def taux_cumule(tx: dict, t: float) -> float:
    """Taux cumulé H(t) = intégrale de 0 à t du taux de panne h (forme exacte, partagée avec l'animation)."""
    if tx["type"] == "constante":
        return tx["lambda"] * t
    if tx["type"] == "lineaire":
        return tx["a"] * t + tx["b"] * t * t / 2
    if tx["type"] == "weibull":
        return (t / tx["theta"]) ** tx["tau"]
    tot, deb = 0.0, 0.0
    for fin, v in zip(list(tx["bornes"]) + [math.inf], tx["valeurs"]):
        if t <= deb:
            break
        tot += v * (min(t, fin) - deb)
        deb = fin
    return tot


def _taux(tx):
    m = "vecto taux_panne : « taux » = {type: constante, lambda} | {type: lineaire, a, b} | {type: weibull, tau, theta} | {type: paliers, bornes, valeurs}"
    if not isinstance(tx, dict) or tx.get("type") not in ("constante", "lineaire", "weibull", "paliers"):
        raise PageInvalide(m)
    ty = tx["type"]
    if ty == "constante" and not (_nb(tx.get("lambda")) and 0.001 <= tx["lambda"] <= 10):
        raise PageInvalide("vecto taux_panne : taux constant, lambda de 0,001 à 10")
    if ty == "lineaire" and not (_nb(tx.get("a")) and _nb(tx.get("b")) and tx["a"] >= 0 and tx["b"] >= 0
                                 and tx["a"] + tx["b"] > 0 and tx["a"] <= 10 and tx["b"] <= 10):
        raise PageInvalide("vecto taux_panne : taux linéaire a + b t, a et b de 0 à 10, non tous deux nuls")
    if ty == "weibull" and not (_nb(tx.get("tau")) and _nb(tx.get("theta")) and 1 <= tx["tau"] <= 5
                                and 0 < tx["theta"] <= 10000):
        raise PageInvalide("vecto taux_panne : Weibull, tau de 1 à 5 et theta positif")
    if ty == "paliers":
        b, v = tx.get("bornes"), tx.get("valeurs")
        if (not isinstance(b, list) or not isinstance(v, list) or not 1 <= len(b) <= 4 or len(v) != len(b) + 1
                or not all(_nb(x) and x > 0 for x in b) or b != sorted(b) or len(set(b)) != len(b)
                or not all(_nb(x) and 0 < x <= 10 for x in v)):
            raise PageInvalide("vecto taux_panne : paliers, 1 à 4 bornes croissantes et une valeur de plus (0 à 10)")


def taux_panne(d: dict) -> int:
    """Taux de panne h(t) (« taux » : constante, lineaire a + b t, weibull tau theta ou paliers) : en bas la
    courbe de h ; l'aire dorée sous h de 0 à « t » [t1] balayée, qui vaut le taux cumulé H(t1) ; en haut la
    survie S(t) = exp(-H(t)) tracée en même temps, avec S(t1) ; avec « t » = [t1, t2], l'aire entre t1 et t2 et
    la survie conditionnelle P(T > t2 | T > t1) = exp(-(H(t2) - H(t1))). Étapes : taux ; aire cumulée ; survie ;
    [conditionnelle]."""
    _exiger(d, "taux", "t")
    _taux(d["taux"])
    t = d["t"]
    if not isinstance(t, list) or not 1 <= len(t) <= 2 or not all(_nb(v) and v > 0 for v in t) or t != sorted(t) \
            or len(set(t)) != len(t):
        raise PageInvalide("vecto taux_panne : « t » = [t1] ou [t1, t2] croissants et positifs")
    if taux_cumule(d["taux"], t[-1]) > 6:
        raise PageInvalide("vecto taux_panne : survie trop faible en t (taux cumulé au plus 6)")
    if "t_max" in d and not (_nb(d["t_max"]) and d["t_max"] > t[-1]):
        raise PageInvalide("vecto taux_panne : « t_max » au-delà de t")
    return 4 if len(t) == 2 else 3


ANIMATIONS = {f.__name__: f for f in (axe_tronque, double_echelle, surface, puissances_10, somme, ecarts_moyenne,
                                       fraction_grille, histogramme, evenements, deux_des, frequence, arbre_choix,
                                       cases_choix, venn, anniversaires, tableau_croise, arbre_proba, loi_discrete,
                                       binomiale_arbre, loi_comptage, densite_aire, loi_jointe, somme_iid,
                                       esperance_totale, repartition, fgm, integrale_double, ordre, paiement,
                                       portefeuille, croissance, actualisation, fractionnement, perpetuite,
                                       amortissement, prix_rendement, arbre_bayes, binomiale_poisson,
                                       mediane_moyenne, densite_survie, grands_nombres, convolution,
                                       taux_panne)}
