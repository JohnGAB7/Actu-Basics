"""Module S01, séance 1 : taux de sondage, fréquence de sinistres et part de contrats sinistrés. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/test_parcours_seances.py -k stat
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""


def sampling_rate(n, N):
    """Share of the population in the sample: n / N."""
    raise NotImplementedError


def claim_frequency(claims, exposures):
    """Number of claims divided by the total exposure, in policy-years."""
    raise NotImplementedError


def share_with_claim(claims):
    """Share of policies with at least one claim."""
    raise NotImplementedError
