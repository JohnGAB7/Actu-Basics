"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""
from math import factorial


def taylor_exp(x, n):
    return sum(x ** k / factorial(k) for k in range(n + 1))


def taylor_log1p(x, n):
    return sum((-1) ** (k + 1) * x ** k / k for k in range(1, n + 1))


def relative_error(approx, exact):
    return abs(approx - exact) / abs(exact)
