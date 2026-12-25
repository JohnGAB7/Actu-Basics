"""Module A3, séance 3 : rentes viagères. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/a3/test_s03_rentes.py
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""

K, S, G, C, OMEGA = 1000450.59, 0.999106875782, 0.999549614043, 1.103798111448, 116

def l(x):
    """Number of survivors at integer age x (copy your session 1 code)."""
    raise NotImplementedError

def temporary_annuity_due(x, n, i):
    """Sum over k = 0 .. n-1 of v**k * l(x + k) / l(x): payments at the start of each year while alive."""
    raise NotImplementedError

def annuity_due(x, i):
    """Whole life annuity-due: temporary annuity up to the end of the table (OMEGA)."""
    raise NotImplementedError

def deferred_annuity_due(x, n, i):
    """n-year deferred annuity-due: v**n * l(x + n) / l(x) * annuity_due(x + n, i)."""
    raise NotImplementedError
