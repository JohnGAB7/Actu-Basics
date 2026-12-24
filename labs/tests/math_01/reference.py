"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""


def rule_of_three(x, y, x_new):
    return y / x * x_new


def sum_linear(values, a, b):
    return sum(a * x + b for x in values)


def gauss(n):
    return n * (n + 1) // 2
