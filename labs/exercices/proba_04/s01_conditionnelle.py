"""Module P04, séance 1 : probabilité conditionnelle, indépendance et tirages sans remise. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/test_parcours_seances.py -k proba
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""


def conditional(p_a_and_b, p_b):
    """P(A | B) = P(A and B) / P(B), with P(B) > 0."""
    raise NotImplementedError


def is_independent(p_a, p_b, p_a_and_b, tol=1e-9):
    """True if P(A and B) = P(A) x P(B), up to tol."""
    raise NotImplementedError


def all_good_without_replacement(good, total, k):
    """Probability that k draws without replacement among total items all fall among the good ones."""
    raise NotImplementedError
