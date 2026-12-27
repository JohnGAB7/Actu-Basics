"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""
from bisect import bisect_right
from itertools import accumulate


def class_counts(values, edges):
    counts = [0] * (len(edges) - 1)
    for v in values:
        i = bisect_right(edges, v) - 1
        if 0 <= i < len(counts):
            counts[i] += 1
    return counts


def cumulative(freqs):
    return list(accumulate(freqs))


def densities(freqs, edges):
    return [f / (b - a) for f, a, b in zip(freqs, edges, edges[1:])]
