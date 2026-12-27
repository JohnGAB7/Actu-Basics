"""Module S06, séance 1 : effectifs par classe, fréquences cumulées et hauteurs d'histogramme. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/test_parcours_seances.py -k stat
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""


def class_counts(values, edges):
    """Counts of values in each class [edges[i], edges[i + 1]), left bound included, right bound excluded."""
    raise NotImplementedError


def cumulative(freqs):
    """Running totals: [f1, f1 + f2, f1 + f2 + f3, ...]."""
    raise NotImplementedError


def densities(freqs, edges):
    """Histogram heights: frequency of each class divided by its width."""
    raise NotImplementedError
