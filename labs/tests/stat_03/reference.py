"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""


def response_rate(respondents, asked):
    return respondents / asked


def weighted_mean(means, weights):
    return sum(w * m for m, w in zip(means, weights)) / sum(weights)


def measurement_bias(measures, true_value):
    return sum(measures) / len(measures) - true_value
