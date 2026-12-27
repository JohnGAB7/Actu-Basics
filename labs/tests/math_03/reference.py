"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""


def poly_derivative(coeffs):
    return [k * a for k, a in enumerate(coeffs)][1:]


def derivative_numeric(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def integral_trapezoid(f, a, b, n):
    h = (b - a) / n
    return h * (f(a) / 2 + sum(f(a + i * h) for i in range(1, n)) + f(b) / 2)
