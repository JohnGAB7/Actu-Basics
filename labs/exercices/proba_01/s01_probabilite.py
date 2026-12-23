"""Module P01, séance 1 : loi de probabilité finie, contraire et issues équiprobables. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/test_parcours_seances.py -k proba
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""


def missing_probability(known):
    """The probability that makes a finite distribution sum to 1: 1 - sum(known)."""
    raise NotImplementedError


def complement(p):
    """Probability of the complement of an event of probability p."""
    raise NotImplementedError


def equally_likely(event, omega):
    """P(event) when the outcomes of omega are equally likely: card(event) / card(omega)."""
    raise NotImplementedError
