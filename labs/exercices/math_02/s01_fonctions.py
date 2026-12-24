"""Module M02, séance 1 : pente d'une droite, croissance à taux constant et temps de doublement. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/test_parcours_seances.py -k math
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""
from math import log


def slope(x1, y1, x2, y2):
    """Slope of the line through (x1, y1) and (x2, y2), with x1 != x2."""
    raise NotImplementedError


def grow(start, rate, n):
    """Value after n periods of growth at a constant rate: start x (1 + rate) ** n."""
    raise NotImplementedError


def doubling_time(rate):
    """Number of periods n such that (1 + rate) ** n = 2. Use log, the natural logarithm."""
    raise NotImplementedError
