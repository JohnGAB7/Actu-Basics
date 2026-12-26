"""Module V11, séance 1 : produit de matrices, déterminant 2 x 2 et résolution d'un système 2 x 2. À toi d'écrire le corps des fonctions.

Les matrices sont des listes de lignes : [[a, b], [c, d]].
Lance les tests : python -m pytest tests/test_parcours_seances.py -k math
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""


def mat_mult(A, B):
    """Product AB of an n x m matrix and an m x p matrix, as a list of rows."""
    raise NotImplementedError


def det2(A):
    """Determinant ad - bc of the 2 x 2 matrix [[a, b], [c, d]]."""
    raise NotImplementedError


def solve2(A, b):
    """Solution [x, y] of A [x, y] = b for a 2 x 2 matrix with non-zero determinant (Cramer's rule)."""
    raise NotImplementedError
