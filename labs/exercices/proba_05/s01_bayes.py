"""Module P05, séance 1 : formule des probabilités totales et formule de Bayes. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/test_parcours_seances.py -k proba
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""


def total_probability(priors, likelihoods):
    """P(A) = sum of P(B_i) x P(A | B_i) over a partition B_1, ..., B_k."""
    raise NotImplementedError


def posteriors(priors, likelihoods):
    """List of P(B_i | A) for every i, by Bayes' theorem."""
    raise NotImplementedError


def positive_predictive_value(prevalence, sensitivity, false_positive_rate):
    """P(ill | positive test) for a screening test."""
    raise NotImplementedError
