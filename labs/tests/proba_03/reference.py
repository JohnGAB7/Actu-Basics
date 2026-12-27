"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""
from math import perm


def union(p_a, p_b, p_a_and_b):
    return p_a + p_b - p_a_and_b


def complement(p):
    return 1 - p


def birthday(n, days=365):
    if n > days:
        return 1.0
    return 1 - perm(days, n) / days ** n
