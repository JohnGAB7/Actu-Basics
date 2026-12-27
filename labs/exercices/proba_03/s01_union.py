"""Module P03, séance 1 : formule de l'union, règle du complément et paradoxe des anniversaires. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/test_parcours_seances.py -k proba
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""


def union(p_a, p_b, p_a_and_b):
    """P(A or B) = P(A) + P(B) - P(A and B)."""
    raise NotImplementedError


def complement(p):
    """P(not A) = 1 - P(A)."""
    raise NotImplementedError


def birthday(n, days=365):
    """Probability that at least two of n people share a birthday, with equally likely days."""
    raise NotImplementedError
