"""Module S02, séance 1 : proportion, moyennes de tous les échantillons possibles et biais d'une méthode. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/test_parcours_seances.py -k stat
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""
from itertools import combinations


def proportion(count, n):
    """Share of the n sampled units that have the feature: count / n."""
    raise NotImplementedError


def sample_means(values, n):
    """Mean of every possible sample of n distinct units. combinations(values, n) gives every group of n."""
    raise NotImplementedError


def method_bias(estimates, true_value):
    """Bias of a method: the average of its estimates minus the true value."""
    raise NotImplementedError
