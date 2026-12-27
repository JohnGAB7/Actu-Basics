"""Calcul exact (fractions) des lois jointes à deux variables, pour l'animation `loi_jointe`.

Sans dépendance : importé par catalogue_lois_jointes.py (contrôle des données, moteur) et par lois_jointes.py (Manim).

- Une densité est un polynôme en x et y, écrit simplement : "6x", "24xy", "x+y", "3/2(x^2+y^2)" n'est pas accepté
  (pas de parenthèses) : écrire "3/2x^2+3/2y^2".
- Un support est une suite d'inégalités linéaires, enchaînées ou séparées par des virgules : "0 < x < y < 1",
  "0 <= x <= 2, 0 <= y <= x". Le support est convexe (intersection de demi-plans) et borné.
- Un événement est une inégalité linéaire de plus : "x + y < 1".

Toutes les aires, marginales et probabilités sont calculées exactement, jamais saisies dans la fiche.
"""
from __future__ import annotations

import re
from fractions import Fraction as F

# ------------------------------------------------------------------ lecture des expressions linéaires et polynomiales
_NB = r"\d+(?:[.,]\d+)?(?:/\d+)?"


def _nombre(s: str) -> F:
    s = s.replace(",", ".")
    if "/" in s:
        a, b = s.split("/")
        return F(a) / F(b)
    return F(s)


def _termes(expr: str) -> list[str]:
    e = expr.replace(" ", "").replace("−", "-").replace("*", "").replace("·", "")
    if not e:
        raise ValueError("expression vide")
    if e[0] not in "+-":
        e = "+" + e
    return re.findall(r"[+-][^+-]+", e)


def polynome(expr: str) -> dict:
    """"6x-6x^2" -> {(1, 0): 6, (2, 0): -6} (clé : puissances de x et de y)."""
    p: dict = {}
    for t in _termes(expr):
        m = re.fullmatch(rf"([+-])({_NB})?((?:[xy](?:\^\d+)?)*)", t)
        if not m or (m.group(2) is None and not m.group(3)):
            raise ValueError(f"terme illisible « {t} »")
        c = _nombre(m.group(2)) if m.group(2) else F(1)
        if m.group(1) == "-":
            c = -c
        px = py = 0
        for v, e in re.findall(r"([xy])(?:\^(\d+))?", m.group(3)):
            k = int(e) if e else 1
            if v == "x":
                px += k
            else:
                py += k
        p[(px, py)] = p.get((px, py), F(0)) + c
    return {k: v for k, v in p.items() if v != 0}


def lineaire(expr: str) -> tuple[F, F, F]:
    """"x+y-1" -> (1, 1, -1) : coefficients de x, de y et constante."""
    a = b = c = F(0)
    for t in _termes(expr):
        m = re.fullmatch(rf"([+-])({_NB})?([xy])?", t)
        if not m or (m.group(2) is None and not m.group(3)):
            raise ValueError(f"terme illisible « {t} »")
        k = _nombre(m.group(2)) if m.group(2) else F(1)
        if m.group(1) == "-":
            k = -k
        if m.group(3) == "x":
            a += k
        elif m.group(3) == "y":
            b += k
        else:
            c += k
    return a, b, c


def inegalites(texte: str) -> list[tuple[F, F, F, bool]]:
    """"0 < x < y < 1" -> demi-plans (a, b, c, stricte) signifiant a·x + b·y < c (ou ≤ si non stricte)."""
    res = []
    for morceau in texte.split(","):
        jetons = re.split(r"(<=|>=|≤|≥|<|>)", morceau.replace(" ", ""))
        if len(jetons) < 3 or len(jetons) % 2 == 0:
            raise ValueError(f"inégalité illisible « {morceau.strip()} »")
        for i in range(0, len(jetons) - 2, 2):
            g, op, d = jetons[i], jetons[i + 1], jetons[i + 2]
            ag, bg, cg = lineaire(g)
            ad, bd, cd = lineaire(d)
            a, b, c = ag - ad, bg - bd, cd - cg            # g < d  <=>  (g - d) < 0
            if op in (">", ">=", "≥"):
                a, b, c = -a, -b, -c
            if a == 0 and b == 0:
                raise ValueError(f"inégalité sans x ni y « {g}{op}{d} »")
            res.append((a, b, c, op in ("<", ">")))
    return res


# ------------------------------------------------------------------ géométrie : polygone convexe des demi-plans
def polygone(demi_plans, boite=F(1000)) -> list[tuple[F, F]]:
    """Sommets (sens trigonométrique) de l'intersection des demi-plans, par découpage d'une grande boîte."""
    pts = [(-boite, -boite), (boite, -boite), (boite, boite), (-boite, boite)]
    for a, b, c, _ in demi_plans:
        nouveaux = []
        for i, p in enumerate(pts):
            q = pts[(i + 1) % len(pts)]
            vp, vq = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
            if vp <= 0:
                nouveaux.append(p)
            if (vp < 0 < vq) or (vq < 0 < vp):
                t = vp / (vp - vq)
                nouveaux.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        pts = []
        for p in nouveaux:                               # sommets confondus retirés
            if not pts or p != pts[-1]:
                pts.append(p)
        if len(pts) > 1 and pts[0] == pts[-1]:
            pts.pop()
        if len(pts) < 3:
            return []
    if any(abs(v) >= boite for p in pts for v in p):
        raise ValueError("support non borné")
    return pts


def aire_polygone(pts) -> F:
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))) / 2


# ------------------------------------------------------------------ tranches : bornes linéaires par morceaux
def morceaux(demi_plans, pts, sens: str = "x"):
    """Découpe l'intégration selon `sens` ("x" : tranches verticales, y entre deux droites ; "y" : tranches
    horizontales). Renvoie [(u, v, bas, haut)] où la variable de tranche va de u à v et l'autre variable de bas(t) à
    haut(t), bas et haut étant des droites (c0, c1) : c0 + c1·t."""
    i = 0 if sens == "x" else 1
    bas, haut = [], []
    for a, b, c, _ in demi_plans:
        at, ao = (a, b) if sens == "x" else (b, a)       # coefficient de la variable de tranche, de l'autre
        if ao > 0:
            haut.append((c / ao, -at / ao))
        elif ao < 0:
            bas.append((c / ao, -at / ao))
    ts = sorted({p[i] for p in pts})
    res = []
    for u, v in zip(ts, ts[1:]):
        m = (u + v) / 2
        lo = max(bas, key=lambda d: d[0] + d[1] * m) if bas else None
        hi = min(haut, key=lambda d: d[0] + d[1] * m) if haut else None
        if lo is None or hi is None:
            raise ValueError("support non borné")
        if res and res[-1][2] == lo and res[-1][3] == hi:
            res[-1] = (res[-1][0], v, lo, hi)
        else:
            res.append((u, v, lo, hi))
    return res


def valeur_droite(d, t):
    return d[0] + d[1] * t


# ------------------------------------------------------------------ polynômes
def _binome(n, k):
    r = 1
    for j in range(k):
        r = r * (n - j) // (j + 1)
    return r


def integrer_tranche(p: dict, bas, haut, sens: str = "x") -> dict:
    """∫ p dy de bas(x) à haut(x) (sens "x") ou ∫ p dx de bas(y) à haut(y) (sens "y") : polynôme d'une variable
    {puissance: coefficient}."""
    res: dict = {}
    for (px, py), c in p.items():
        pt, po = (px, py) if sens == "x" else (py, px)   # puissance de la variable de tranche, de l'autre
        n = po + 1
        for borne, signe in ((haut, 1), (bas, -1)):
            for k in range(n + 1):                       # (c0 + c1 t)^n = Σ C(n,k) c0^(n-k) c1^k t^k
                coef = signe * c / n * _binome(n, k) * borne[0] ** (n - k) * borne[1] ** k
                if coef:
                    res[pt + k] = res.get(pt + k, F(0)) + coef
    return {k: v for k, v in res.items() if v != 0}


def integrer_1d(q: dict, u, v) -> F:
    return sum(c * (F(v) ** (k + 1) - F(u) ** (k + 1)) / (k + 1) for k, c in q.items())


def evaluer_1d(q: dict, t) -> float:
    return float(sum(c * F(t) ** k for k, c in q.items()))


def evaluer(p: dict, x, y) -> float:
    return float(sum(c * F(x) ** a * F(y) ** b for (a, b), c in p.items()))


def masse(p, demi_plans, pts, sens="x") -> F:
    return sum((integrer_1d(integrer_tranche(p, lo, hi, sens), u, v) for u, v, lo, hi in morceaux(demi_plans, pts, sens)), F(0))


# ------------------------------------------------------------------ écriture mathtext
def frac_tex(v: F, lg: str = "fr", grand: bool = False) -> str:
    v = F(v)
    s = "-" if v < 0 else ""
    v = abs(v)
    if v.denominator == 1:
        return s + str(v.numerator)
    if v.denominator in (2, 4, 5, 8, 10, 20, 25) and not grand:
        t = f"{float(v):g}"
        return s + (t.replace(".", "{,}") if lg == "fr" else t)
    return s + (rf"\dfrac{{{v.numerator}}}{{{v.denominator}}}" if grand else f"{v.numerator}/{v.denominator}")


def droite_tex(d, var: str, lg: str = "fr") -> str:
    """(1, -1) en x -> "1-x"."""
    c0, c1 = F(d[0]), F(d[1])
    s = ""
    if c0 != 0 or c1 == 0:
        s = frac_tex(c0, lg)
    if c1 != 0:
        k = abs(c1)
        terme = (var if k == 1 else frac_tex(k, lg) + var)
        s = (s + ("+" if c1 > 0 else "-") + terme) if s else (("-" if c1 < 0 else "") + terme)
    return s


def poly1_tex(q: dict, var: str, lg: str = "fr") -> str:
    """Polynôme d'une variable, puissances croissantes : 6x-6x^2."""
    s = ""
    for k in sorted(q):
        c = q[k]
        if c == 0:
            continue
        m = abs(c)
        v = "" if k == 0 else (var if k == 1 else f"{var}^{{{k}}}")
        corps = (frac_tex(m, lg) if (m != 1 or not v) else "") + v
        s += ("-" if c < 0 else ("+" if s else "")) + corps
    return s or "0"


def poly2_tex(p: dict, lg: str = "fr") -> str:
    """Polynôme en x et y : les lettres d'un même terme séparées par un point (DEC-120)."""
    s = ""
    for (a, b) in sorted(p, key=lambda k: (-(k[0] + k[1]), -k[0])):
        c = p[(a, b)]
        m = abs(c)
        lettres = [f for f in ((("x" if a == 1 else f"x^{{{a}}}") if a else ""), (("y" if b == 1 else f"y^{{{b}}}") if b else "")) if f]
        v = r"\cdot ".join(lettres)
        corps = (frac_tex(m, lg) if (m != 1 or not v) else "") + v
        s += ("-" if c < 0 else ("+" if s else "")) + corps
    return s or "0"
