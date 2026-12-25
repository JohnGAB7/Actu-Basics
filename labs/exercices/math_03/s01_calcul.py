"""Module L05, séance 1 : dérivée d'un polynôme, dérivée approchée et intégrale par la méthode des trapèzes. À toi d'écrire le corps des fonctions.

Lance les tests : python -m pytest tests/test_parcours_seances.py -k math
Un test « skipped » veut dire que la fonction n'est pas encore écrite.
"""


def poly_derivative(coeffs):
    """Coefficients [a0, a1, a2, ...] of a0 + a1 x + a2 x^2 + ... -> coefficients of its derivative."""
    raise NotImplementedError


def derivative_numeric(f, x, h=1e-5):
    """Central difference (f(x + h) - f(x - h)) / (2h), close to f'(x)."""
    raise NotImplementedError


def integral_trapezoid(f, a, b, n):
    """Trapezoid rule with n equal steps between a and b, close to the integral of f from a to b."""
    raise NotImplementedError
