"""Module S05, séance 1 : évolution en pourcentage, hausses enchaînées et taux pour 1 000. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/test_parcours_seances.py -k stat
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""


def percent_change(old, new):
    """Relative change from old to new, as a decimal: (new - old) / old."""
    raise NotImplementedError


def chain(rates):
    """Overall change after successive changes given as decimals (0.2 for +20%, -0.1 for -10%)."""
    raise NotImplementedError


def rate_per_1000(events, exposed):
    """Number of events per 1,000 exposed units."""
    raise NotImplementedError
