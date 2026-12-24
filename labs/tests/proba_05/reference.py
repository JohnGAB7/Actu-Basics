"""Corrigé indépendant, utilisé seulement pour vérifier que les tests et les contenus sont justes.
Ne pas l'ouvrir avant d'avoir fait l'exercice."""


def total_probability(priors, likelihoods):
    return sum(p * l for p, l in zip(priors, likelihoods))


def posteriors(priors, likelihoods):
    joint = [p * l for p, l in zip(priors, likelihoods)]
    total = sum(joint)
    return [j / total for j in joint]


def positive_predictive_value(prevalence, sensitivity, false_positive_rate):
    return posteriors([prevalence, 1 - prevalence], [sensitivity, false_positive_rate])[0]
