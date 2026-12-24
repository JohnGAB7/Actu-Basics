"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""
from math import prod


def percent_change(old, new):
    return new / old - 1


def chain(rates):
    return prod(1 + r for r in rates) - 1


def rate_per_1000(events, exposed):
    return 1000 * events / exposed
