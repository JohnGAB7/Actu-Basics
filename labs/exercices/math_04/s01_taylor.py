"""Module M04, séance 1 : polynômes de Taylor de l'exponentielle et du logarithme, erreur relative. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/test_parcours_seances.py -k math
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""


def taylor_exp(x, n):
    """Taylor polynomial of e^x at 0, up to degree n: sum of x^k / k! for k = 0..n."""
    raise NotImplementedError


def taylor_log1p(x, n):
    """Taylor polynomial of ln(1 + x) at 0, up to degree n: sum of (-1)^(k+1) x^k / k for k = 1..n."""
    raise NotImplementedError


def relative_error(approx, exact):
    """|approx - exact| / |exact|."""
    raise NotImplementedError
