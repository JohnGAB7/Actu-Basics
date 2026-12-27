"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""


def sampling_rate(n, N):
    return n / N


def claim_frequency(claims, exposures):
    return sum(claims) / sum(exposures)


def share_with_claim(claims):
    return sum(1 for c in claims if c > 0) / len(claims)
