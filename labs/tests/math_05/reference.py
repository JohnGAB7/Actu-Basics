"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""


def mat_mult(A, B):
    colonnes = list(zip(*B))
    return [[sum(a * b for a, b in zip(ligne, col)) for col in colonnes] for ligne in A]


def det2(A):
    (a, b), (c, d) = A
    return a * d - b * c


def solve2(A, b):
    (a, c_), (c, d) = A
    det = a * d - c_ * c
    # Inverse of A: (1/det) [[d, -c_], [-c, a]]
    return [(d * b[0] - c_ * b[1]) / det, (-c * b[0] + a * b[1]) / det]
