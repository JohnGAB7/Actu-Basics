"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""
from math import comb, isclose


def conditional(p_a_and_b, p_b):
    return p_a_and_b / p_b


def is_independent(p_a, p_b, p_a_and_b, tol=1e-9):
    return isclose(p_a_and_b, p_a * p_b, abs_tol=tol)


def all_good_without_replacement(good, total, k):
    return comb(good, k) / comb(total, k)
