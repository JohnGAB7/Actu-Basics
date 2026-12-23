"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""


def missing_probability(known):
    return 1 - sum(known)


def complement(p):
    return 1 - p


def equally_likely(event, omega):
    omega = set(omega)
    return len(set(event) & omega) / len(omega)
