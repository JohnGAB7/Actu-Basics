"""Module S03, séance 1 : taux de réponse, moyenne pondérée et biais d'un instrument. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/test_parcours_seances.py -k stat
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""


def response_rate(respondents, asked):
    """Share of the units asked who answered: respondents / asked."""
    raise NotImplementedError


def weighted_mean(means, weights):
    """Mean of group means weighted by group sizes: sum(w * m) / sum(w)."""
    raise NotImplementedError


def measurement_bias(measures, true_value):
    """Bias of an instrument: the average of its measures minus the true value."""
    raise NotImplementedError
