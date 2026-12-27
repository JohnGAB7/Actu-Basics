"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""
import math


def slope(x1, y1, x2, y2):
    return (y2 - y1) / (x2 - x1)


def grow(start, rate, n):
    return start * math.exp(n * math.log1p(rate))


def doubling_time(rate):
    return math.log(2) / math.log1p(rate)
