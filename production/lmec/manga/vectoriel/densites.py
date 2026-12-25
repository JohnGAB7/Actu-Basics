"""Lois normale, du khi-deux, de Student et de Fisher : densité, fonction de répartition et quantile, en Python pur
(math seul), pour que le contrôle des fiches, les tests et le rendu Manim utilisent exactement les mêmes nombres.

`loi` : « normale », « khi2 », « student » ou « fisher » ; `ddl` : liste des degrés de liberté (vide, [k] ou [k1, k2])."""
from __future__ import annotations

import math

PARAMETRES = {"normale": 0, "khi2": 1, "student": 1, "fisher": 2}


def _gamma_inc(a: float, x: float) -> float:
    """Fonction gamma incomplète régularisée P(a, x), par sa série à termes positifs."""
    if x <= 0:
        return 0.0
    terme = somme = 1.0
    n = 0
    while terme > 1e-16 * somme:
        n += 1
        terme *= x / (a + n)
        somme += terme
    return min(1.0, somme * math.exp(a * math.log(x) - x - math.lgamma(a + 1)))


def _beta_inc(a: float, b: float, x: float) -> float:
    """Fonction bêta incomplète régularisée I_x(a, b), par sa série à termes positifs."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    if x > (a + 1) / (a + b + 2):
        return 1 - _beta_inc(b, a, 1 - x)
    terme = somme = 1.0
    n = 0
    while terme > 1e-16 * somme:
        terme *= (a + b + n) / (a + 1 + n) * x
        somme += terme
        n += 1
    ln = a * math.log(x) + b * math.log1p(-x) + math.lgamma(a + b) - math.lgamma(a + 1) - math.lgamma(b)
    return min(1.0, somme * math.exp(ln))


def densite(loi: str, ddl, x: float) -> float:
    if loi == "normale":
        return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
    if loi == "student":
        k = ddl[0]
        return math.exp(math.lgamma((k + 1) / 2) - math.lgamma(k / 2) - (k + 1) / 2 * math.log1p(x * x / k)) / math.sqrt(k * math.pi)
    if x <= 0:
        return 0.0
    if loi == "khi2":
        k = ddl[0]
        return math.exp((k / 2 - 1) * math.log(x) - x / 2 - k / 2 * math.log(2) - math.lgamma(k / 2))
    a, b = ddl[0] / 2, ddl[1] / 2
    r = ddl[0] / ddl[1]
    return math.exp(a * math.log(r) + (a - 1) * math.log(x) - (a + b) * math.log1p(r * x)
                    + math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b))


def repartition(loi: str, ddl, x: float) -> float:
    """P(X ≤ x)."""
    if loi == "normale":
        return 0.5 * math.erfc(-x / math.sqrt(2))
    if loi == "khi2":
        return _gamma_inc(ddl[0] / 2, x / 2)
    if loi == "student":
        k = ddl[0]
        q = 0.5 * _beta_inc(k / 2, 0.5, k / (k + x * x))
        return 1 - q if x >= 0 else q
    if x <= 0:
        return 0.0
    k1, k2 = ddl
    return _beta_inc(k1 / 2, k2 / 2, k1 * x / (k1 * x + k2))


def quantile_loi(loi: str, ddl, p: float) -> float:
    """Quantile d'ordre p : le nombre q tel que P(X ≤ q) = p (dichotomie)."""
    bas, haut = (-1.0, 1.0) if loi in ("normale", "student") else (0.0, 1.0)
    while repartition(loi, ddl, haut) < p:
        haut *= 2
    while bas < 0 and repartition(loi, ddl, bas) > p:
        bas *= 2
    for _ in range(100):
        m = (bas + haut) / 2
        bas, haut = (m, haut) if repartition(loi, ddl, m) < p else (bas, m)
    return (bas + haut) / 2


def moments(loi: str, ddl) -> tuple:
    """Espérance et variance (None si elles n'existent pas)."""
    if loi == "normale":
        return 0.0, 1.0
    if loi == "khi2":
        return float(ddl[0]), 2.0 * ddl[0]
    if loi == "student":
        k = ddl[0]
        return (0.0 if k > 1 else None), (k / (k - 2) if k > 2 else None)
    a, b = ddl
    return (b / (b - 2) if b > 2 else None), (2 * b * b * (a + b - 2) / (a * (b - 2) ** 2 * (b - 4)) if b > 4 else None)
