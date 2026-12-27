"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""
from itertools import combinations


def proportion(count, n):
    return count / n


def sample_means(values, n):
    return [sum(groupe) / n for groupe in combinations(values, n)]


def method_bias(estimates, true_value):
    return sum(estimates) / len(estimates) - true_value
